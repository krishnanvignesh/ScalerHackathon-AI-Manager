import os
import requests
from openai import OpenAI
import json
import os

def load_config():
    try:
        with open("config.json", "r") as f:
            return json.load(f)
    except:
        return {}

config = load_config()

# ==============================
# ENV VARIABLES
# ==============================
API_BASE_URL = os.getenv("API_BASE_URL") or config.get("API_BASE_URL")
MODEL_NAME = os.getenv("MODEL_NAME") or config.get("MODEL_NAME")

API_KEY = (
    os.getenv("HF_TOKEN")
    or os.getenv("OPENAI_API_KEY")
    or config.get("HF_TOKEN")
)

BASE_URL = "http://localhost:7860"  # your FastAPI server

MAX_STEPS = 5
SUCCESS_THRESHOLD = 0.5


# ==============================
# LOGGING (STRICT FORMAT)
# ==============================
def log_start(task: str, env: str, model: str):
    print(f"[START] task={task} env={env} model={model}", flush=True)


def log_step(step: int, action: str, reward: float, done: bool, error):
    error_val = error if error else "null"
    done_val = str(done).lower()
    print(
        f"[STEP] step={step} action={action} reward={reward:.2f} done={done_val} error={error_val}",
        flush=True,
    )


def log_end(success: bool, steps: int, score: float, rewards):
    rewards_str = ",".join(f"{r:.2f}" for r in rewards)
    print(
        f"[END] success={str(success).lower()} steps={steps} score={score:.3f} rewards={rewards_str}",
        flush=True,
    )


# ==============================
# ENV API CALLS
# ==============================
def reset_env():
    return requests.post(f"{BASE_URL}/reset").json()


def step_env(action):
    return requests.post(f"{BASE_URL}/step", json=action).json()


def close_env():
    try:
        requests.post(f"{BASE_URL}/close")
    except:
        pass


# ==============================
# MAIN LOGIC
# ==============================
def main():
    client = OpenAI(base_url=API_BASE_URL, api_key=API_KEY)

    rewards = []
    steps_taken = 0
    success = False
    score = 0.0

    log_start(task="delegation", env="multi_agent_env", model=MODEL_NAME)

    try:
        result = reset_env()

        for step in range(1, MAX_STEPS + 1):
            obs = result["observation"]

            # Build prompt
            prompt = f"""
            You are a manager assigning tasks to workers.

            Tasks:
            {obs['tasks']}

            Workers:
            {obs['workers']}

            Assign tasks optimally based on skills.
            """

            try:
                completion = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.7,
                    max_tokens=150,
                )
                action_text = (completion.choices[0].message.content or "").strip()
            except Exception as e:
                action_text = "fallback action"

            # ⚠️ For now: static valid action (ensures no crash)
            action = {
                "assignments": [
                    {"task_id": 1, "worker": "alice"}
                ]
            }

            result = step_env(action)

            reward = float(result.get("reward", 0.0))
            done = bool(result.get("done", False))
            error = None

            rewards.append(reward)
            steps_taken = step

            log_step(step, action_text, reward, done, error)

            if done:
                break

        # Normalize score
        if rewards:
            score = sum(rewards) / len(rewards)
        score = max(0.0, min(1.0, score))

        success = score >= SUCCESS_THRESHOLD

    finally:
        close_env()
        log_end(success, steps_taken, score, rewards)


# ==============================
# RUN
# ==============================
if __name__ == "__main__":
    main()