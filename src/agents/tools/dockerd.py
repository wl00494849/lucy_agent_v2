import httpx
import logging
from langchain_core.tools import StructuredTool
from src.agents.tools.schema import DockerAction
from src.core.config import settings

class Dockerd():
    def __init__(self):
        self.dockerd_url = settings.DOCKERD_HOST

    def get_tools(self) -> list[StructuredTool]:
        return [
            StructuredTool.from_function(coroutine=self.dockerd_images_list),
            StructuredTool.from_function(coroutine=self.dockerd_containers_list),
            StructuredTool.from_function(coroutine=self.dockerd_start_container, args_schema=DockerAction),
            StructuredTool.from_function(coroutine=self.dockerd_stop_container, args_schema=DockerAction),
        ]
    
    async def dockerd_images_list(self):
        """
        Call the internal Docker API to retrieve images data.
        """
        async with httpx.AsyncClient(timeout=10,verify=False) as client:
            try:
                respones = await client.get(url=self.dockerd_url + "/images")
                return respones.json()
            except Exception as exc:
                logging.exception(exc)

    async def dockerd_containers_list(self):
        """
        Call the internal Docker API to retrieve containers data.
        """
        async with httpx.AsyncClient(timeout=10,verify=False) as client:
            try:
                respones = await client.get(url=self.dockerd_url + "/containers")
                return respones.json()
            except Exception as exc:
                logging.exception(exc)

    async def dockerd_start_container(
            self,
            container_id:str,
            tags:str
        ):
        """
        Start docker container
        """
        async with httpx.AsyncClient(timeout=10,verify=False) as client:
            try:
                respones = await client.post(
                    url=self.dockerd_url + "/start",
                    json={
                        "image_id":container_id,
                        "tags":tags
                    }
                )

                return respones.json()

            except Exception as exc:
                logging.exception(exc)

    async def dockerd_stop_container(
            self,
            container_id:str,
            tags:str
        ):
        """
        Stop docker container
        """
        async with httpx.AsyncClient(timeout=10,verify=False) as client:
            try:
                respones = await client.post(
                    url=self.dockerd_url + "/stop",
                    json={
                        "image_id":container_id,
                        "tags":tags
                    }
                )

                return respones.json()

            except Exception as exc:
                logging.exception(exc)
                