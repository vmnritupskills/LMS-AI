from fastapi import APIRouter
from app.services.question_generator import generate_questions

router = APIRouter()

@router.post("/generate")
def generate(payload: dict):
    return generate_questions(payload)
@router.post("/generate")
def generate(payload: dict):

    topic = payload["topic"]
    difficulty = payload["difficulty"]
    qtype = payload["type"]

    if qtype == "mcq":
        return generate_mcq(topic, difficulty)

    elif qtype == "coding":
        return generate_coding(topic, difficulty)

    elif qtype == "hybrid":
        mcq_count = payload["mcq_count"]
        code_count = payload["code_count"]

        return {
            "mcq": generate_mcq(topic, difficulty, mcq_count),
            "coding": generate_coding(topic, difficulty, code_count)
        }
