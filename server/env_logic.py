import random

class MultiAgentEnv:

    def __init__(self):
        self.tasks = []
        self.completed = []
        self.step_count = 0

        self.workers = {
            "alice": {"skill": "coding", "speed": 0.9},
            "bob": {"skill": "writing", "speed": 0.7},
            "charlie": {"skill": "analysis", "speed": 0.8},
        }

    def reset(self):
        self.tasks = random.choice([
            [{"id": 1, "type": "coding", "difficulty": 0.8}],
            [
                {"id": 1, "type": "coding", "difficulty": 0.8},
                {"id": 2, "type": "writing", "difficulty": 0.5}
            ],
            [
                {"id": 1, "type": "coding", "difficulty": 0.8},
                {"id": 2, "type": "writing", "difficulty": 0.5},
                {"id": 3, "type": "analysis", "difficulty": 0.7}
            ]
        ])
        self.completed = []
        self.step_count = 0
        return self.get_obs()

    def get_obs(self):
        return {
            "tasks": self.tasks,
            "workers": self.workers,
            "completed": self.completed,
            "step": self.step_count
        }

    def step(self, action):
        self.step_count += 1
        reward = 0.0

        for assign in action["assignments"]:
            task = next((t for t in self.tasks if t["id"] == assign["task_id"]), None)

            if not task:
                reward -= 0.2
                continue

            worker = self.workers.get(assign["worker"])

            if not worker:
                reward -= 0.2
                continue

            if worker["skill"] == task["type"]:
                reward += task["difficulty"]
                self.completed.append(task["id"])
            else:
                reward -= 0.1

        done = len(self.completed) == len(self.tasks) or self.step_count >= 5

        reward = max(0.0, min(1.0, reward))
        return self.get_obs(), reward, done