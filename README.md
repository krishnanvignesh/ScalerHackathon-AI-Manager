# 🚀 Multi-Agent Task Delegation Environment (OpenEnv)

## 📌 Overview

The **Multi-Agent Task Delegation Environment** simulates a real-world managerial scenario where an AI agent acts as a **task manager** responsible for assigning tasks to a pool of workers based on their skills.

This environment is designed to evaluate an agent’s ability to:

* Understand task requirements
* Match tasks to appropriate workers
* Optimize task completion efficiency
* Maximize cumulative reward over multiple steps

It follows the **OpenEnv specification** and exposes a standard API:

```
reset() → observation  
step(action) → observation, reward, done  
state() → current state  
```

---

## 🎯 Real-World Motivation

This environment models a common real-world workflow:

* Project management
* Team task assignment
* Resource allocation in organizations

It reflects challenges such as:

* Skill matching
* Limited resources
* Sequential decision making

---

## 🧠 Environment Design

### 👥 Workers

Each worker has a specific skill:

| Worker  | Skill    |
| ------- | -------- |
| alice   | coding   |
| bob     | writing  |
| charlie | analysis |

---

### 🧾 Tasks

Each task contains:

* `id` → unique identifier
* `type` → required skill
* `difficulty` → reward weight

Example:

```json
{
  "id": 1,
  "type": "coding",
  "difficulty": 0.8
}
```

---

## 🎮 Action Space

The agent assigns tasks to workers:

```json
{
  "assignments": [
    {"task_id": 1, "worker": "alice"}
  ]
}
```

---

## 👁️ Observation Space

```json
{
  "tasks": [...],
  "workers": {...},
  "completed": [...],
  "step": 1
}
```

---

## 🏆 Reward Function

The reward is designed to provide **dense feedback**:

### ✅ Positive Reward

* Correct skill match:

  ```
  reward += task_difficulty
  ```

### ❌ Penalties

* Wrong assignment:

  ```
  reward -= 0.1
  ```
* Invalid task/worker:

  ```
  reward -= 0.2
  ```

### 🎯 Final Reward

* Normalized to range `[0.0, 1.0]`

---

## 📊 Tasks & Difficulty Levels

### 🟢 Easy

* 1–2 tasks
* Clear skill mapping

### 🟡 Medium

* 3–4 tasks
* Mixed task types

### 🔴 Hard

* 5+ tasks
* Requires prioritization and efficient assignment

---

## ⚙️ API Endpoints

| Endpoint | Description             |
| -------- | ----------------------- |
| `/reset` | Initializes environment |
| `/step`  | Executes action         |
| `/state` | Returns current state   |
| `/close` | Cleans up environment   |

---

## 🐳 Setup Instructions

### 1️⃣ Build Docker Image

```bash
docker build -t multi-agent-env .
```

### 2️⃣ Run Container

```bash
docker run -p 7860:7860 multi-agent-env
```

### 3️⃣ Test API

```bash
curl -X POST http://localhost:7860/reset
```

---

## 🧪 Inference Script

The environment includes `inference.py` which:

* Uses OpenAI-compatible API
* Interacts with the environment
* Outputs structured logs:

```
[START]
[STEP]
[END]
```

---

## 🔑 Environment Variables

Before running inference:

```bash
export API_BASE_URL=...
export MODEL_NAME=...
export HF_TOKEN=...
export IMAGE_NAME=multi-agent-env
```

---

## 📈 Baseline Performance

* Static assignment policy used
* Produces consistent but suboptimal scores
* Serves as reproducible baseline

---

## 🧱 Project Structure

```
multi_agent_env/
│
├── server/
│   ├── main.py
│   ├── env_logic.py
│   ├── models.py
│
├── tasks/
│   ├── easy.py
│   ├── medium.py
│   ├── hard.py
│
├── openenv.yaml
├── inference.py
├── Dockerfile
├── requirements.txt
└── README.md
```

---

## ✅ OpenEnv Compliance

* Typed Observation & Action models
* step/reset/state implemented
* Reward range: [0.0, 1.0]
* Dockerized environment
* Compatible with `openenv validate`

---

## 🚀 Future Improvements

* Worker availability constraints
* Task dependencies (graph-based execution)
* Time-based penalties
* Multi-step planning optimization

---

## 🏁 Conclusion

This environment provides a **real-world, scalable, and challenging benchmark** for evaluating AI agents in:

* Task allocation
* Resource optimization
* Sequential decision-making

It bridges the gap between **toy environments and practical applications**, making it highly valuable for agent research and benchmarking.

---
