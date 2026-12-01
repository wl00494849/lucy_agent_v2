from typing import Literal
from pydantic import BaseModel, Field

class DockerAction(BaseModel):
    """
    The parameter object required to Start or Stop Docker container.
    """

    container_id:str = Field(description="Container ID")
    action: Literal["start","stop"]= Field(description="Docker action")

class CreateGoogleCalender(BaseModel):
    """
    The parameter object required to create a calendar event.
    """

    summary: str = Field(description="Calender schedule  summary")
    start_time: str = Field(description="Calender schedule Start Time (ISO 8601, including time zone)")
    end_time: str = Field(description="Calender schedule End Time (ISO 8601, including time zone)")
    description: str = Field(description="Calender shcedule detail")
