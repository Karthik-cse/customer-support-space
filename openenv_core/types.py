# openenv_core/types.py

from pydantic import BaseModel

class ObservationType(BaseModel):
    pass

class ActionType(BaseModel):
    pass

class RewardType(BaseModel):
    reward: float