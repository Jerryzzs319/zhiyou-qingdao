from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse
from models.schemas import ChatRequest
from services.llm_service import stream_chat_response

router = APIRouter()

@router.post("/streaming")
async def chat_streaming(req: ChatRequest):
    query = req.query
    session_id = req.session_id
    
    # 将底层的异步 Generator 配合 ndjson (Newline Delimited JSON) MIME type 输出给前端流式引擎
    return StreamingResponse(
        stream_chat_response(query, session_id), 
        media_type="application/x-ndjson"
    )
