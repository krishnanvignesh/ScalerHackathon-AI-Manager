from fastapi import FastAPI
from server.env_logic import MultiAgentEnv

app = FastAPI()
env = MultiAgentEnv()

@app.post("/reset")
def reset():
    obs = env.reset()
    return {"observation": obs, "reward": 0.0, "done": False}

@app.post("/step")
def step(action: dict):
    obs, reward, done = env.step(action)
    return {"observation": obs, "reward": reward, "done": done}

@app.post("/close")
def close():
    return {"status": "closed"}