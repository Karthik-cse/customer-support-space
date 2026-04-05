# openenv_core/base.py

from typing import Any, Dict

class BaseEnv:
    def __init__(self):
        self._state: Dict[str, Any] = {}

    def reset(self, *args, **kwargs) -> Any:
        raise NotImplementedError("reset must be implemented by subclass")

    def step(self, action: Any) -> Any:
        raise NotImplementedError("step must be implemented by subclass")

    def state(self) -> Dict[str, Any]:
        return self._state