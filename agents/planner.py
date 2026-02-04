from pydantic import BaseModel
from typing import List

class Plan(BaseModel):
    steps: List[str]

def planner_agent(user_query: str) -> Plan:
    steps = [
        "Analyze the user query",
        "Decide which external APIs are needed",
        "Execute API calls via executor agent",
        "Validate and verify the response"
    ]
    return Plan(steps=steps)