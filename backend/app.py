from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn
from pathlib import Path

from routes import chat, analysis, report

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

app = FastAPI(
    title="智游青岛 - 企业运营分析与决策支持系统 API",
    description="大语言模型赋能的文旅产业智能决策分析后端接口",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Allow all origins for dev
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(chat.router, prefix="/api/v1/chat", tags=["问询智能体"])
app.include_router(analysis.router, prefix="/api/v1/analysis", tags=["企业评估"])
app.include_router(report.router, prefix="/api/v1/report", tags=["定制化报告"])

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok", "message": "智游青岛 API 服务运行中"}

if FRONTEND_DIR.exists():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")

if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
