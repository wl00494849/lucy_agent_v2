from pydantic import BaseModel
from typing import Optional

class LineBotRequest(BaseModel):
    uid:Optional[str]
    prompt:Optional[str]