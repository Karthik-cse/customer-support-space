from pydantic import BaseModel
from typing import Optional

class Observation(BaseModel):
    email_text: str
    priority: Optional[str] = None

class Action(BaseModel):
    classification: str  # low, medium, high
    response: str        # agent reply text

class Reward(BaseModel):
    reward: float