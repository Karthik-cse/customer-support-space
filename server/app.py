# server/app.py
from fastapi import FastAPI
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from my_env.my_env_v4 import MyEnvV4Env, MyEnvV4Action  # your environment classes

app = FastAPI()

# Global env instance (for simplicity, one env per server)
env_instance = None

@app.post("/reset")
async def reset_env():
    global env_instance
    env_instance = MyEnvV4Env()  # initialize your environment
    obs = env_instance.reset()
    return {"observation": obs.dict(), "done": False, "reward": 0.0, "info": {}}

@app.post("/step")
async def step_env(action: dict):
    global env_instance
    if env_instance is None:
        return {"error": "Environment not initialized. Call /reset first."}
    action_obj = MyEnvV4Action(**action)
    result = env_instance.step(action_obj)
    return {
        "observation": result.observation.dict(),
        "reward": result.reward,
        "done": result.done,
        "info": result.info
    }

@app.get("/state")
async def get_state():
    global env_instance
    if env_instance is None:
        return {"error": "Environment not initialized. Call /reset first."}
    state = env_instance.state()
    return {"state": state.dict()}

# REQUIRED: callable main() for openenv validation
def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=7860)

# REQUIRED: make script executable
if __name__ == "__main__":
    main()