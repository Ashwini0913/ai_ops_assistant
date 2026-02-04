##GenAI Multi-Agent Ops Assistant

This project is a simple multi-agent GenAI system built as part of the TrulyMadly GenAI Intern technical assignment.
It demonstrates agent-based planning, execution using real APIs, and verification of results in an end-to-end workflow.

##Features

.Multi-agent architecture (Planner, Executor, Verifier)

.Structured outputs using Pydantic

.Integration with real third-party APIs

.FastAPI backend

.Runs locally with a single command

##Architecture Overview
.Agents
  1.Planner Agent
   .Analyzes the user query
   .Generates a structured plan of execution steps

  2.Executor Agent
   .Calls external APIs based on the plan
   .Fetches real-world data

  3.Verifier Agent
   .Validates API responses
   .Ensures completeness and correctness of results

##Flow
User Query → Planner → Executor → Verifier → Final Response

##Integrated APIs

1.Agify API

.Predicts age based on name

.https://api.agify.io

2.Genderize API

.Predicts gender based on name

.https://api.genderize.io

##Setup Instructions (Local)
1. Clone the repository
git clone <your-github-repo-url>
cd ai_ops_assistant

2. Create & activate virtual environment
python -m venv venv
venv\Scripts\activate

3. Install dependencies
pip install -r requirements.txt

4. Run the application
uvicorn main:app --reload

##Running the Project

Open your browser and test:

http://127.0.0.1:8000/run?query=ashwini

##Example Prompts

/run?query=ashwini

/run?query=rahul

/run?query=priya

/run?query=ananya

/run?query=arjun

##Environment Variables

No API keys are required.

Example .env.example:

No environment variables required for public APIs


##Known Limitations / Trade-offs

Uses public APIs with probabilistic predictions

No persistent storage or caching

Simple rule-based planning (can be extended using LLMs)

Limited to name-based inference only

##Conclusion

This project demonstrates a clean, extensible multi-agent GenAI architecture with real API integrations and 
structured outputs, fulfilling all mandatory requirements of the assignment.