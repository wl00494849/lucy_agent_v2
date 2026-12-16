from langchain.agents import create_agent
from langchain_openai import ChatOpenAI 
from langchain.messages import ToolMessage,AIMessage
from src.core.config import settings
from src.agents.tools.dockerd import Dockerd
from src.agents.tools.google_tool import GoogleTool
import logging

class LineBotAgent():
    def __init__(
            self,
            system_prompt:str = None,
            model:str="gpt-6.1-terra"
        ):
        _dockerd = Dockerd()
        _google = GoogleTool()

        self.TOOL = [
            *_dockerd.get_tools(),
            *_google.get_tools()
        ]

        self._langchain_llm = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model=model,
            timeout=30,
            max_retries=3,
            temperature=0.3,
            reasoning_effort="none"
        )

        self._agent = create_agent(
            model=self._langchain_llm,
            system_prompt=system_prompt,
            tools=self.TOOL
        )

    async def ainvoke(self,prompt:str)->str:

        msg = {
            "messages": [
                {
                    "role":"user",
                    "content":prompt
                }
            ]
        }

        result = await self._agent.ainvoke(msg)
        messages = result["messages"]

        for message in messages:

            if isinstance(message, AIMessage):
                for tool_call in message.tool_calls:
                    logging.info(f"Tool: {tool_call['name']}")
                    logging.info(f"Param: {tool_call['args']}")

            elif isinstance(message, ToolMessage):
                logging.info(f"Tool: {message.name}")
                logging.info(f"result: {message.content}")

        logging.info(messages[-1].usage_metadata)
        response = result["messages"][-1].content

        return response