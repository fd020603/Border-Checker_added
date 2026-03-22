from fastapi import FastAPI
from app.api.merge import router as merge_router # 1단계에서 만든 라우터

app = FastAPI(
    title="Border Checker API",
    version="0.1.0",
    description="Policy-based data sovereignty assessment API"
)

# 1단계 API 연결
app.include_router(merge_router)

@app.get("/")
def read_root():
    return {
        "project": "Border Checker",
        "status": "ok",
        "message": "Backend is running"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}