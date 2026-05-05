from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from agent.langgraph_agent import agent
from agent.tools import log_interaction_tool, edit_interaction_tool

router = APIRouter()


@router.post("/ai-log")
def ai_log(data: dict, db: Session = Depends(get_db)):

    # 🔹 Call LangGraph
    result = agent.invoke({"input": data.get("text")})

    print("AGENT RESULT:", result)

    # 🔹 Safety check
    if result is None:
        return {"error": "Agent failed"}

    # 🔥 Correct extraction
    structured = result.get("data")
    tools_used = result.get("tools_used", [])

    if structured is None:
        return {"error": "No structured output"}

    # 4️⃣ Log Tool
    obj = log_interaction_tool(db, structured)
    tools_used.append("log_interaction")

    # 5️⃣ Edit Tool
    obj = edit_interaction_tool(db, obj)
    tools_used.append("edit_interaction")

    print("TOOLS USED:", tools_used)

    return {
    "hcp_name": obj.hcp_name,
    "topics": obj.topics,
    "sentiment": obj.sentiment,
    "follow_up": obj.follow_up,
    "date": obj.date,
    "time": obj.time,
    "outcomes": obj.outcomes,
    "tools_used": tools_used
}