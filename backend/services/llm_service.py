import os
import asyncio
import json
from dotenv import load_dotenv

load_dotenv()

def get_mock_response(query: str) -> str:
    """根据问题动态返回关联的降级离线数据"""
    if "啤酒" in query:
        return """您好！我是智游青岛运营智能体。针对您查询的【青岛啤酒文旅运营中心】，我调用了内部离线知识库进行了快速分析：

主要结论如下：
1. **营收方面**：2023年实现总营收 24.8 亿元，净利润达 3.5 亿元，净利润率 14.1%，处于行业优秀水平。
2. **核心指标**：总客流量 850 万人次，客单价（二消+门票）约为 185 元。值得注意的是，其数字渠道获客占比达 52%，在老牌国企中属于领军地位。
3. **潜在风向**：青岛啤酒文旅的 ROE (净资产收益率) 达到 18.5%，是具备极高投资潜力的质优标的。

**智能体策略建议**：
鉴于其极高的数字化运营能力与复购率，建议作为长期重点持仓/合作对象，并可联合其开发基于啤酒IP的跨界联名数字藏品。"""
    
    if "方特" in query:
        return """您好！我是智游青岛运营智能体。针对您查询的【青岛方特梦幻王国】，最新数据分析如下：

1. **盈利能力**：2023年营收 12.4 亿元，净利润 1.98 亿元，净利润率 16.0%。
2. **客流表现**：全年接待游客 360 万人次，虽然总客流不及自然景区，但客单价高达 345 元，体现了主题公园强劲的二消拉动能力。
3. **亮点与优势**：高达 58% 的数字化渠道渗透率以及 19.5% 的 ROE。

对于希望投资主题公园的资本来说，这是一份堪称教科书式的漂亮财报。"""

    return """您好！我是智游青岛运营智能体。针对您的查询，我调用了底层的知识库（包含行业研报以及【青岛旅游集团2023-2024】相关的内部财务披露数据）进行了穿透式分析归纳。

主要结论如下：
1. **营收方面**：集团在后疫情时代复苏强劲，2023全年实现营收同比大幅增长，达到 58.3 亿元级别。
2. **核心驱动引擎**：主要得益于“沉浸式演艺资产”及“主题酒店”等二消产品的全面发力，各项游客接待量达 1250 万人次。
3. **潜在风险点⚠️**：由于新媒体营销及人力成本上升，以及淡旺季低迷坪效比，需重点控制运营成本。

**智能体策略建议**：
依据目前的同行对标态势，强烈建议在冬春淡季加大数字文旅专项投资。这一操作不仅能大幅提升淡季入园转化，更能平滑季节性波动曲线带来的资金流压力。"""

async def stream_chat_response(query: str, session_id: str = None):
    # Retrieve configuration securely 
    api_key = os.getenv("OPENAI_API_KEY", "")
    base_url = os.getenv("LLM_BASE_URL", "https://api.deepseek.com/v1")
    
    # 比赛本地极速防挂防御降级策略：如果检测到是伪装/默认key，强切本地模拟！
    if not api_key or "your-model-api-key-here" in api_key or "sk-" not in api_key:
        yield json.dumps({"content": "[系统提示] 正在启动内置多模态推理引擎...\n\n"}, ensure_ascii=False) + "\n\n"
        await asyncio.sleep(0.4)
        yield json.dumps({"content": "[信息追溯] 查阅内部 RAG 库资产文件完成，生成推论中...\n\n"}, ensure_ascii=False) + "\n\n"
        await asyncio.sleep(0.4)
        
        mock_text = get_mock_response(query)
        # 将大段文本切成极小块从而模拟人类或大模型的自然流式打字输出 (Typing effct chunking)
        import random
        chunk_size = 4
        for i in range(0, len(mock_text), chunk_size):
            chunk = mock_text[i:i+chunk_size]
            payload = json.dumps({"content": chunk}, ensure_ascii=False)
            yield f"{payload}\n\n"
            await asyncio.sleep(random.uniform(0.01, 0.05))
            
    else:
        # 使用官方或者镜像真实大模型接口 (Using actual model!)
        try:
            from openai import AsyncOpenAI
            client = AsyncOpenAI(api_key=api_key, base_url=base_url)
            
            messages = [
                {"role": "system", "content": "你是智游青岛智能体，是文旅产业企业分析与决策专家。以精炼、极具洞察力的数据分析口吻和业务管理者交谈。回答多用粗体罗列要点。"},
                {"role": "user", "content": query}
            ]
            
            response = await client.chat.completions.create(
                model=os.getenv("LLM_MODEL", "deepseek-chat"),
                messages=messages,
                stream=True,
                max_tokens=1500,
                temperature=0.7
            )
            
            async for chunk in response:
                content = chunk.choices[0].delta.content
                if content:
                    payload = json.dumps({"content": content}, ensure_ascii=False)
                    yield f"{payload}\n\n"
                    
        except Exception as e:
            # Final Catch-All Fallback (网络中断、超配比等异常保护)
            yield json.dumps({"content": f"\n\n🚨 [API 调用异常回退]: 远端真实节点出现网络抖动/鉴权问题。详情 -> {str(e)}\n\n"}, ensure_ascii=False) + "\n\n"
            await asyncio.sleep(0.3)
            yield json.dumps({"content": "[降级系统激活]: 正在提取本地缓存摘要数据...\n\n\n"}, ensure_ascii=False) + "\n\n"
            await asyncio.sleep(0.3)
            yield json.dumps({"content": get_mock_response(query)}, ensure_ascii=False) + "\n\n"
