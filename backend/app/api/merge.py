# backend/app/api/merge.py
from fastapi import APIRouter
from app.services.merge_service import merge_and_derive

router = APIRouter(prefix="/api/v1", tags=["merge"])

@router.post("/merge")
def merge_input_api(aws_data: dict, manual_data: dict):
    result = merge_and_derive(aws_data, manual_data)
    return {"status": "success", "merged_input": result}