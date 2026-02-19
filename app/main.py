from fastapi import FastAPI
from app.routes import foods

app = FastAPI(title="AI Meal Planner API")

app.include_router(foods.router)
