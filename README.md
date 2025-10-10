LangGraph + Bedrock KB Agent (RAG) with short-term memory on AWS.
Setup
1) python -m venv .venv && source .venv/bin/activate   (Windows: .venv\Scripts\activate)
2) pip install -r requirements.txt
3) cp config/.env.example .env and edit values
4) uvicorn app.main:app --reload --port 8000
Test
curl -sX POST "http://localhost:8000/chat" -H "Content-Type: application/json" -H "X-Session-Id: demo-1" -d '{"tenant_id":"t1","user_id":"u1","message":"What does the onboarding runbook say?"}'
