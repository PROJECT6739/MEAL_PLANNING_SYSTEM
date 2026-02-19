from fastapi import APIRouter
from app.db import supabase

router = APIRouter()

@router.get("/foods")
def get_foods():
    response = supabase.table("foods").select("*").execute()
    return response.data
