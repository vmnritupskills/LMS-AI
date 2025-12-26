from fastapi import APIRouter
from app.services.solution_generator import generate_solution

router = APIRouter()

@router.post("/solution")
def solution(data: dict):
    return generate_solution(data)
