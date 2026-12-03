from fastapi import APIRouter
from src.api.schemas.linebot import LineBotRequest
from src.agents.linebot.agent import LineBotAgent
import httpx

router = APIRouter()

@router.post("/linebot-agent")
async def linebot_agent(param:LineBotRequest):
    agent = LineBotAgent()
    response = await agent.ainvoke(prompt=param.prompt)
    return response
