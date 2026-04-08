from pydantic import BaseModel
from typing import List

class TaskAssignment(BaseModel):
    task_id: int
    worker: str

class Action(BaseModel):
    assignments: List[TaskAssignment]

class Observation(BaseModel):
    tasks: list
    workers: dict
    completed: list
    step: int
    last_action_error: str | None = None