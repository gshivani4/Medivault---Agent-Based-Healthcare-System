from fastapi import APIRouter
from pydantic import BaseModel

from app.llm.agent import ask_agent

router = APIRouter(prefix="/agent", tags=["Agent"])


class AgentRequest(BaseModel):
    query: str


@router.post("/ask")
def ask_agent_api(req: AgentRequest):
    result = ask_agent(req.query)
    return {"answer": result}
