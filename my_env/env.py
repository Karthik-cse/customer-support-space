import random
from typing import List
from .models import Observation, Action, Reward
from .graders import grader_easy, grader_medium, grader_hard

class CustomerSupportEnv:
    """OpenEnv-compliant customer support email triage environment"""
    def __init__(self):
        self.emails = [
            {"text": "My order hasn't arrived", "class": "high"},
            {"text": "I want to change my password", "class": "low"},
            {"text": "Billing issue on my account", "class": "medium"},
        ]
        self.current_idx = 0
        self.done = False
        self.history: List[Action] = []

    def reset(self):
        self.current_idx = 0
        self.done = False
        self.history = []
        email = self.emails[self.current_idx]
        return Observation(email_text=email["text"], priority=None)

    def step(self, action: Action):
        email = self.emails[self.current_idx]
        reward = self._compute_reward(action, email)
        self.history.append(action)
        self.current_idx += 1
        if self.current_idx >= len(self.emails):
            self.done = True
            next_obs = Observation(email_text="", priority=None)
        else:
            next_email = self.emails[self.current_idx]
            next_obs = Observation(email_text=next_email["text"], priority=None)
        return next_obs, Reward(reward=reward), self.done, {}

    def _compute_reward(self, action: Action, email: dict) -> float:
        # Reward based on task difficulty
        easy = grader_easy(action.classification, email["class"])
        medium = grader_medium(action.classification, email["class"], action.response)
        hard = grader_hard(action.classification, email["class"], action.response, ["urgent","immediately"])
        # Weighted sum for demonstration
        return 0.3*easy + 0.3*medium + 0.4*hard

    def state(self):
        return {
            "current_idx": self.current_idx,
            "history": self.history,
            "done": self.done
        }