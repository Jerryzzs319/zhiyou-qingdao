from fastapi import APIRouter, HTTPException
from models.schemas import ReportRequest
from services import generator

router = APIRouter()

@router.post("/generate")
async def generate_report_endpoint(req: ReportRequest):
    """
    自动生成海量行业研究总结框架与归因落点。
    """
    try:
        result = await generator.generate_analytical_report(req.enterprise_id, req.report_type)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
