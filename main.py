from fastapi import FastAPI
from agents.planner import planner_agent
from agents.executor import executor_agent
from agents.verifier import verifier_agent

app = FastAPI()

@app.get("/run")
def run(query: str):
    plan = planner_agent(query)
    execution = executor_agent(query)
    verification = verifier_agent(execution)

    return {
        "plan": plan.dict(),
        "execution": execution,
        "verification": verification
    }
