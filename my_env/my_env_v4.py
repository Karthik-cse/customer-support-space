# src/my_env/my_env_v4.py

import asyncio
from typing import List, Optional, Dict
from pydantic import BaseModel
from openenv_core import BaseEnv, ObservationType, ActionType, RewardType

# -----------------------------
# Observation / Action / Reward
# -----------------------------

class MyEnvV4Observation(ObservationType):
    email_subject: str
    email_body: str
    echoed_response: Optional[str] = None

class MyEnvV4Action(ActionType):
    classification: str  # high / medium / low
    response: str

class MyEnvV4Reward(RewardType):
    reward: float  # 0.0 -> 1.0

# -----------------------------
# Task Definitions
# -----------------------------

TASKS = {
    "easy": [
        {"subject": "Order status", "body": "Where is my order?"},
        {"subject": "Password reset", "body": "I forgot my password."},
    ],
    "medium": [
        {"subject": "Billing issue", "body": "I was charged twice for my order."},
        {"subject": "Change address", "body": "I want to change my shipping address."},
    ],
    "hard": [
        {"subject": "Delayed shipment", "body": "My order is late and I need it urgently."},
        {"subject": "Refund request", "body": "I want a refund for a defective product."},
    ],
}

CLASSIFICATION_REWARD = {"high": 1.0, "medium": 0.7, "low": 0.5}

# -----------------------------
# Environment
# -----------------------------

class MyEnvV4Env(BaseEnv):
    def __init__(self):
        super().__init__()
        self.current_task: Optional[str] = None
        self.emails: List[Dict] = []
        self.step_count: int = 0
        self.max_steps: int = 5
        self.done: bool = False
        self.last_observation: Optional[MyEnvV4Observation] = None

    async def reset(self, task: str = "easy") -> MyEnvV4Observation:
        if task not in TASKS:
            raise ValueError(f"Unknown task: {task}")
        self.current_task = task
        self.emails = TASKS[task].copy()
        self.step_count = 0
        self.done = False
        obs = self._next_email()
        self.last_observation = obs
        return obs

    def _next_email(self) -> MyEnvV4Observation:
        if not self.emails:
            self.done = True
            return MyEnvV4Observation(
                email_subject="",
                email_body="",
                echoed_response=""
            )
        email = self.emails.pop(0)
        return MyEnvV4Observation(
            email_subject=email["subject"],
            email_body=email["body"],
            echoed_response=None
        )

    async def step(self, action: MyEnvV4Action) -> Dict:
        if self.done:
            return {
                "observation": self.last_observation,
                "reward": MyEnvV4Reward(reward=0.0),
                "done": True,
                "info": {}
            }

        # -----------------------------
        # Compute reward
        # -----------------------------
        reward_value = 0.0

        # Partial reward for classification
        reward_value += CLASSIFICATION_REWARD.get(action.classification, 0.0) * 0.5

        # Partial reward for meaningful response length
        if action.response and len(action.response.strip()) > 10:
            reward_value += 0.5  # normalized to max 1.0

        reward_value = min(reward_value, 1.0)  # clamp to 1.0

        self.step_count += 1
        obs = self._next_email()
        obs.echoed_response = action.response
        self.last_observation = obs

        if self.step_count >= self.max_steps or self.done:
            self.done = True

        return {
            "observation": obs,
            "reward": MyEnvV4Reward(reward=reward_value),
            "done": self.done,
            "info": {}
        }

    async def state(self) -> Dict:
        return {
            "current_task": self.current_task,
            "remaining_emails": len(self.emails),
            "step_count": self.step_count,
            "done": self.done
        }

# -----------------------------
# Optional: Docker / HF Support
# -----------------------------

@classmethod
async def from_docker_image(cls, image_name: str):
    # Dummy for OpenEnv inference; replace with real container call if needed
    return cls()