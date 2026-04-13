from fastapi import APIRouter, HTTPException
from models.schemas import EvaluationRequest
from services import evaluator

router = APIRouter()

@router.post("/evaluate")
async def evaluate_enterprise_endpoint(req: EvaluationRequest):
    """
    处理来自 Web 中控台的“企业综合打分与盘点”指令。
    该接口直接拉通底层的知识库读取系统。
    """
    try:
        # 调用核心算法单元
        result = evaluator.evaluate_enterprise(req.enterprise_id, req.year)
        if result.get("status") == "not_found":
            raise HTTPException(status_code=404, detail=result["message"])
            
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
