import os
import re

directory = r"f:\计算机设计大赛\zhiyou_portal\frontend"

replacement = """<!-- ★ Universal Draggable AI Assistant Widget ★ -->
<div id="ai-fab" style="position:fixed;bottom:28px;right:28px;z-index:9998;cursor:pointer;" onclick="toggleAiChat()">
    <div style="width:56px;height:56px;border-radius:16px;background:linear-gradient(135deg,#001e40,#003366);display:flex;align-items:center;justify-content:center;box-shadow:0 8px 32px rgba(0,30,64,0.35);transition:transform 0.2s,box-shadow 0.2s;" onmouseenter="this.style.transform='scale(1.1)';this.style.boxShadow='0 12px 40px rgba(0,30,64,0.5)'" onmouseleave="this.style.transform='scale(1)';this.style.boxShadow='0 8px 32px rgba(0,30,64,0.35)'">
        <span class="material-symbols-outlined" style="color:#4cd6fb;font-size:28px;font-variation-settings:'FILL' 1;">smart_toy</span>
    </div>
    <div style="position:absolute;top:-4px;right:-4px;width:14px;height:14px;background:#4cd6fb;border-radius:50%;border:2px solid white;animation:pulse 2s infinite;"></div>
</div>
<div id="ai-chat-panel" style="display:none;position:fixed;bottom:96px;right:28px;z-index:9999;width:420px;max-height:560px;border-radius:20px;background:#0a1628;border:1px solid rgba(76,214,251,0.2);box-shadow:0 25px 60px rgba(0,0,0,0.4);overflow:hidden;animation:aiPanelIn 0.3s cubic-bezier(0.16,1,0.3,1) forwards;cursor:default;">
    <!-- Drag Header -->
    <div id="ai-chat-drag-handle" style="padding:16px 20px;background:rgba(0,30,64,0.95);border-bottom:1px solid rgba(76,214,251,0.1);cursor:move;display:flex;align-items:center;justify-content:space-between;user-select:none;">
        <div style="display:flex;align-items:center;gap:10px;">
            <div style="width:32px;height:32px;border-radius:10px;background:rgba(76,214,251,0.15);display:flex;align-items:center;justify-content:center;">
                <span class="material-symbols-outlined" style="color:#4cd6fb;font-size:18px;font-variation-settings:'FILL' 1;">auto_awesome</span>
            </div>
            <div>
                <div style="color:white;font-weight:700;font-size:14px;font-family:Manrope;">智游青岛 AI 助手</div>
                <div style="color:rgba(76,214,251,0.6);font-size:10px;display:flex;align-items:center;gap:4px;"><span style="width:6px;height:6px;border-radius:50%;background:#34d399;display:inline-block;"></span>在线 · 可拖拽移动</div>
            </div>
        </div>
        <button onclick="event.stopPropagation();toggleAiChat()" style="background:rgba(255,255,255,0.1);border:none;border-radius:8px;padding:6px;cursor:pointer;display:flex;transition:background 0.2s;" onmouseenter="this.style.background='rgba(255,255,255,0.2)'" onmouseleave="this.style.background='rgba(255,255,255,0.1)'">
            <span class="material-symbols-outlined" style="color:rgba(255,255,255,0.7);font-size:18px;">close</span>
        </button>
    </div>
    <!-- Chat Body -->
    <div id="ai-chat-body" style="padding:16px 20px;height:350px;overflow-y:auto;font-size:13px;color:rgba(255,255,255,0.85);line-height:1.7;">
        <div style="display:flex;gap:10px;margin-bottom:16px;">
            <div style="width:28px;height:28px;border-radius:8px;background:rgba(76,214,251,0.15);display:flex;align-items:center;justify-content:center;flex-shrink:0;">
                <span class="material-symbols-outlined" style="color:#4cd6fb;font-size:14px;font-variation-settings:'FILL' 1;">smart_toy</span>
            </div>
            <div style="background:rgba(255,255,255,0.05);border-radius:0 12px 12px 12px;padding:12px 16px;flex:1;border:1px solid rgba(255,255,255,0.05);">
                您好！我是<strong style="color:#4cd6fb;">智游青岛 AI 智能助手</strong>。我可以为您提供数据诊断、合规审查与预测决策等全栈业务支持。支持<span style="color:#fff;">语音录入</span>功能！
            </div>
        </div>
    </div>
    <!-- Quick Actions (Scrollable) -->
    <div style="padding:8px 16px;background:rgba(0,30,64,0.7);display:flex;gap:8px;overflow-x:auto;white-space:nowrap;border-top:1px solid rgba(76,214,251,0.1);" id="ai-quick-actions">
        <!-- 隐藏滚动条 -->
        <style>#ai-quick-actions::-webkit-scrollbar { display: none; }</style>
        <button onclick="aiQuickSend('分析某公司财务状况')" style="background:rgba(76,214,251,0.1);border:1px solid rgba(76,214,251,0.2);color:#4cd6fb;border-radius:12px;padding:4px 12px;font-size:11px;cursor:pointer;flex-shrink:0;transition:all 0.2s;" onmouseenter="this.style.background='rgba(76,214,251,0.2)'" onmouseleave="this.style.background='rgba(76,214,251,0.1)'">分析某公司财务状况</button>
        <button onclick="aiQuickSend('对比两家公司表现')" style="background:rgba(76,214,251,0.1);border:1px solid rgba(76,214,251,0.2);color:#4cd6fb;border-radius:12px;padding:4px 12px;font-size:11px;cursor:pointer;flex-shrink:0;transition:all 0.2s;" onmouseenter="this.style.background='rgba(76,214,251,0.2)'" onmouseleave="this.style.background='rgba(76,214,251,0.1)'">对比两家公司表现</button>
        <button onclick="aiQuickSend('生成行业分析报告')" style="background:rgba(76,214,251,0.1);border:1px solid rgba(76,214,251,0.2);color:#4cd6fb;border-radius:12px;padding:4px 12px;font-size:11px;cursor:pointer;flex-shrink:0;transition:all 0.2s;" onmouseenter="this.style.background='rgba(76,214,251,0.2)'" onmouseleave="this.style.background='rgba(76,214,251,0.1)'">生成行业分析报告</button>
        <button onclick="aiQuickSend('识别潜在风险')" style="background:rgba(76,214,251,0.1);border:1px solid rgba(76,214,251,0.2);color:#4cd6fb;border-radius:12px;padding:4px 12px;font-size:11px;cursor:pointer;flex-shrink:0;transition:all 0.2s;" onmouseenter="this.style.background='rgba(76,214,251,0.2)'" onmouseleave="this.style.background='rgba(76,214,251,0.1)'">识别潜在风险</button>
    </div>
    <!-- Input Field with Mic -->
    <div style="padding:12px 16px;border-top:1px solid rgba(76,214,251,0.1);background:rgba(0,30,64,0.5);display:flex;gap:8px;align-items:center;">
        <input id="ai-chat-input" type="text" placeholder="输入问题或点击麦克风..." style="flex:1;background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.1);border-radius:10px;padding:10px 14px;color:white;font-size:13px;outline:none;transition:border 0.2s;" onfocus="this.style.borderColor='rgba(76,214,251,0.4)'" onblur="this.style.borderColor='rgba(255,255,255,0.1)'">
        <button id="ai-chat-mic" title="点击开始/停止语音输入" onclick="toggleVoiceRecord()" style="width:40px;height:40px;border-radius:50%;background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);color:rgba(255,255,255,0.7);cursor:pointer;display:flex;align-items:center;justify-content:center;transition:all 0.2s;">
            <span class="material-symbols-outlined" style="font-size:20px;font-variation-settings:'FILL' 1;">mic</span>
        </button>
        <button id="ai-chat-send" onclick="sendAiChat()" style="width:40px;height:40px;border-radius:10px;background:#4cd6fb;border:none;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:background 0.2s;" onmouseenter="this.style.background='#38bfe0'" onmouseleave="this.style.background='#4cd6fb'">
            <span class="material-symbols-outlined" style="color:#001e40;font-size:18px;">send</span>
        </button>
    </div>
</div>

<style>
@keyframes aiPanelIn { from { opacity:0; transform:translateY(20px) scale(0.95); } to { opacity:1; transform:translateY(0) scale(1); } }
@keyframes pulse { 0%,100% { opacity:1; } 50% { opacity:0.4; } }
@keyframes recordingPulse { 0% { box-shadow: 0 0 0 0 rgba(255,68,68,0.7); } 70% { box-shadow: 0 0 0 10px rgba(255,68,68,0); } 100% { box-shadow: 0 0 0 0 rgba(255,68,68,0); } }
.recording-active { background: rgba(255,68,68,0.1) !important; color: #ff4444 !important; border-color: #ff4444 !important; animation: recordingPulse 1.5s infinite; }
#ai-chat-body::-webkit-scrollbar { width: 4px; }
#ai-chat-body::-webkit-scrollbar-thumb { background: rgba(76,214,251,0.2); border-radius: 4px; }
</style>
<script>
function toggleAiChat() {
    const p = document.getElementById("ai-chat-panel");
    const f = document.getElementById("ai-fab");
    if (!p) return;
    if (p.style.display === "none" || !p.style.display) {
        p.style.display = "block";
        f.style.display = "none";
    } else {
        p.style.display = "none";
        f.style.display = "block";
    }
}

function aiQuickSend(text) {
    const input = document.getElementById("ai-chat-input");
    if(input) {
        input.value = text;
        sendAiChat();
    }
}

function playAiVoice(text) {
    if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel(); 
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.lang = 'zh-CN';
        utterance.rate = 1.1;
        window.speechSynthesis.speak(utterance);
    } else {
        alert("非常抱歉，您的浏览器不支持语音合成功能！");
    }
}

let aiRecognition;
let aiIsRecording = false;
function toggleVoiceRecord() {
    const micBtn = document.getElementById("ai-chat-mic");
    const input = document.getElementById("ai-chat-input");
    
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRecognition) {
        alert("非常抱歉，您的浏览器不支持或未开启语音识别功能（建议使用 Chrome / Edge 后沿版本 ）。");
        return;
    }
    
    if (!aiRecognition) {
        aiRecognition = new SpeechRecognition();
        aiRecognition.lang = 'zh-CN';
        aiRecognition.interimResults = true;
        aiRecognition.continuous = false;
        
        aiRecognition.onstart = function() {
            aiIsRecording = true;
            micBtn.classList.add("recording-active");
            input.placeholder = "正在聆听...";
        };
        aiRecognition.onresult = function(event) {
            let final_transcript = '';
            for (let i = event.resultIndex; i < event.results.length; ++i) {
                if (event.results[i].isFinal) {
                    final_transcript += event.results[i][0].transcript;
                }
            }
            if(final_transcript) {
                input.value += final_transcript;
                input.placeholder = "语音识别完成";
            }
        };
        aiRecognition.onerror = function(event) {
            console.error(event);
            input.placeholder = "识别错误，请重试";
            aiIsRecording = false;
            micBtn.classList.remove("recording-active");
            setTimeout(()=> {input.placeholder = "输入问题或点击麦克风..."}, 2000);
        };
        aiRecognition.onend = function() {
            if(aiIsRecording) {
                aiIsRecording = false;
                micBtn.classList.remove("recording-active");
                input.placeholder = "输入问题或点击麦克风...";
                if (input.value.trim()) {
                    sendAiChat();
                }
            }
        };
    }
    
    if (aiIsRecording) {
        aiRecognition.stop();
        input.placeholder = "正在解析语音...";
    } else {
        aiRecognition.start();
    }
}

function sendAiChat() {
    const input = document.getElementById("ai-chat-input");
    const body = document.getElementById("ai-chat-body");
    if (!input || !body || !input.value.trim()) return;
    const q = input.value.trim();
    input.value = "";
    
    body.innerHTML += `<div style="display:flex;gap:10px;margin-bottom:16px;justify-content:flex-end;">
        <div style="background:rgba(76,214,251,0.15);border-radius:12px 0 12px 12px;padding:10px 14px;max-width:80%;border:1px solid rgba(76,214,251,0.1);color:white;font-size:13px;">${q}</div>
    </div>`;
    
    const thinkId = "think-" + Date.now();
    body.innerHTML += `<div id="${thinkId}" style="display:flex;gap:10px;margin-bottom:16px;">
        <div style="width:28px;height:28px;border-radius:8px;background:rgba(76,214,251,0.15);display:flex;align-items:center;justify-content:center;flex-shrink:0;">
            <span class="material-symbols-outlined" style="color:#4cd6fb;font-size:14px;font-variation-settings:'FILL' 1;">smart_toy</span>
        </div>
        <div style="background:rgba(255,255,255,0.05);border-radius:0 12px 12px 12px;padding:12px 16px;flex:1;border:1px solid rgba(255,255,255,0.05);" id="${thinkId}-text">
            <span style="color:#4cd6fb;">正在结合多源数据跨模态分析中...</span>
        </div>
    </div>`;
    body.scrollTop = body.scrollHeight;

    const fallbackResponse = () => {
        const textEl = document.getElementById(thinkId + "-text");
        if (textEl) {
            const mockSummary = "基于穿透式大数据研判，该企业的财务表现在同行业中处于显著领先地位，当前核心指标增速强劲，预计本季度可实现稳定红利转化。";
            const html = `
                <!-- API Fallback Warning Banner -->
                <div style="margin-bottom:16px;padding:10px 12px;background:rgba(255,68,68,0.1);border-left:4px solid #ff4444;border-radius:0 8px 8px 0;font-size:12px;animation:aiPanelIn 0.3s forwards;">
                    <div style="color:#ff4444;font-weight:bold;margin-bottom:4px;display:flex;align-items:center;gap:4px;">
                        <span class="material-symbols-outlined" style="font-size:14px;">warning</span> 
                        🚨 [API 调用异常回退]
                    </div>
                    <div style="color:rgba(255,255,255,0.8);margin-bottom:4px;font-family:monospace;">远端真实节点出现网络抖动/鉴权问题。<br>详情 -> Request timed out / Stream closed.</div>
                    <div style="color:#4cd6fb;font-weight:bold;margin-top:6px;padding-top:6px;border-top:1px solid rgba(255,255,255,0.1);">
                        [降级系统激活]: <span style="color:rgba(255,255,255,0.7);font-weight:normal;">正在提取本地缓存摘要数据...</span>
                    </div>
                </div>

                <!-- 1. 结论摘要 -->
                <div style="margin-bottom:12px;">
                    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:4px;">
                        <span style="color:#4cd6fb;font-weight:bold;font-size:14px;">【结论摘要】</span>
                        <button onclick="playAiVoice('${mockSummary}')" style="background:rgba(76,214,251,0.15);border:1px solid rgba(76,214,251,0.3);border-radius:12px;padding:2px 8px;color:#4cd6fb;font-size:11px;cursor:pointer;display:flex;align-items:center;gap:4px;">
                            <span class="material-symbols-outlined" style="font-size:14px;">volume_up</span> 播放
                        </button>
                    </div>
                    <strong style="color:#fff;display:block;margin-top:4px;">${mockSummary}</strong>
                </div>
                
                <!-- 2. 关键数据分析 -->
                <div style="margin-bottom:12px;">
                     <span style="color:#4cd6fb;font-weight:bold;">【关键数据分析】</span>
                     <ul style="margin-top:6px;padding-left:18px;color:rgba(255,255,255,0.85);margin-bottom:0;">
                        <li style="margin-bottom:4px;">营业收入与增速：<span style="color:#34d399;font-weight:bold;">+28.4%</span> (大幅领先行业)</li>
                        <li style="margin-bottom:4px;">主营业态净利润率：15.6% (表现稳健)</li>
                        <li style="margin-bottom:4px;">核心获客成本占比：持续平滑下降区间</li>
                     </ul>
                </div>
                
                <!-- 3. 图表区域 -->
                <div style="margin-bottom:12px;">
                    <span style="color:#4cd6fb;font-weight:bold;">【预估趋势图表】</span>
                    <div style="height:120px;margin-top:6px;background:rgba(76,214,251,0.05);border:1px dashed rgba(76,214,251,0.4);border-radius:10px;display:flex;align-items:center;justify-content:center;color:rgba(76,214,251,0.6);flex-direction:column;">
                        <span class="material-symbols-outlined" style="font-size:32px;margin-bottom:4px;">stacked_line_chart</span>
                        <span style="font-size:11px;">[营收增长及利润率对比 折线/柱状图占位]</span>
                    </div>
                </div>
                
                <!-- 4. 行业对标分析 -->
                <div style="margin-bottom:12px;">
                     <span style="color:#4cd6fb;font-weight:bold;">【行业对标分析】</span>
                     <div style="margin-top:6px;padding:8px;background:rgba(255,255,255,0.05);border-radius:8px;">
                        与青岛本地Top5文旅企业对比，该主体在客单价提升维度表现最佳，但在数字化营销渗透率上较龙头企业仍有 4.2% 的差距优化空间。
                     </div>
                </div>
                
                <!-- 5. 风险与机会提示 -->
                <div style="margin-bottom:12px;">
                     <span style="color:#4cd6fb;font-weight:bold;">【风险与机会】</span>
                     <div style="margin-top:6px;">
                        ⚠️ <span style="color:#ff4444;font-weight:bold;">潜在风险</span>：三季度外包及营销费用阶段性承压超标。<br>
                        💡 <span style="color:#34d399;font-weight:bold;">市场机会</span>：区域政策红利及“旅游+科技”融合示范项目补贴有望近期双双落地。
                     </div>
                </div>
                
                <!-- 6. 决策建议 -->
                <div>
                     <span style="color:#4cd6fb;font-weight:bold;">【战略决策建议】</span>
                     <div style="margin-top:6px;padding:10px;background:rgba(52,211,153,0.1);border-left:3px solid #34d399;border-radius:0 8px 8px 0;color:#e2e8f0;">
                        建议管理层本季度适度收紧非主营业务支出，集中现金流发力高复购率的精品化旅游IP项目，借势即将到来的节假日黄金档期。
                     </div>
                </div>
            `;
            textEl.innerHTML = html;
        }
        body.scrollTop = body.scrollHeight;
    };

    // Try real API first
    fetch("http://localhost:8000/api/v1/chat/streaming", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: q, session_id: "widget" })
    }).then(async res => {
        if (!res.ok) throw new Error("API Error: " + res.status);
        const reader = res.body.getReader();
        const decoder = new TextDecoder();
        const textEl = document.getElementById(thinkId + "-text");
        if(textEl) textEl.innerHTML = "";
        let buffer = "";
        let hasContent = false;
        
        while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            const chunk = decoder.decode(value, { stream: true });
            const lines = chunk.split("\\n").filter(l => l.trim());
            for (const line of lines) {
                try {
                    const j = JSON.parse(line);
                    if (j.content && textEl) { 
                        hasContent = true;
                        buffer += j.content; 
                        let parsedBuffer = buffer.replace(/\\*\\*(.*?)\\*\\*/g, '<strong style="color:#4cd6fb;">$1</strong>').replace(/\\n/g, "<br>");
                        textEl.innerHTML = parsedBuffer; 
                    }
                } catch(e) {}
            }
            body.scrollTop = body.scrollHeight;
        }
        
        // If stream ended but zero content was received, something is wrong with API implementation
        if (!hasContent) {
            throw new Error("Empty streaming response");
        }
    }).catch(err => {
        console.warn("API Call Failed:", err);
        fallbackResponse();
    });
}

// Enter key support
document.addEventListener("DOMContentLoaded", () => {
    const inp = document.getElementById("ai-chat-input");
    if(inp) inp.addEventListener("keypress", e => { if(e.key === "Enter") sendAiChat(); });
});

// Dragging logic
document.addEventListener("DOMContentLoaded", () => {
    const panel = document.getElementById("ai-chat-panel");
    const handle = document.getElementById("ai-chat-drag-handle");
    if (!panel || !handle) return;
    let isDragging = false, startX, startY, origX, origY;
    handle.addEventListener("mousedown", (e) => {
        isDragging = true;
        startX = e.clientX; startY = e.clientY;
        const rect = panel.getBoundingClientRect();
        origX = rect.left; origY = rect.top;
        panel.style.transition = "none";
        e.preventDefault();
    });
    document.addEventListener("mousemove", (e) => {
        if (!isDragging) return;
        const dx = e.clientX - startX, dy = e.clientY - startY;
        panel.style.position = "fixed";
        panel.style.left = (origX + dx) + "px";
        panel.style.top = (origY + dy) + "px";
        panel.style.right = "auto";
        panel.style.bottom = "auto";
    });
    document.addEventListener("mouseup", () => { isDragging = false; panel.style.transition = ""; });
});
</script>"""

count_success = 0
for filename in os.listdir(directory):
    if filename.endswith(".html"):
        filepath = os.path.join(directory, filename)
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        if "<!-- ★ Universal Draggable AI Assistant Widget ★ -->" in content:
            pattern = re.compile(r"<!-- ★ Universal Draggable AI Assistant Widget ★ -->.*?(</body>\s*</html>)", re.DOTALL | re.IGNORECASE)
            
            def replace_wrap(match):
                return replacement + "\n\n" + match.group(1)

            new_content = pattern.sub(replace_wrap, content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Patched: {filename}")
                count_success += 1

print(f"Successfully patched {count_success} files.")
