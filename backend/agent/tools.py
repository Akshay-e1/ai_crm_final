import json
from datetime import datetime

# 🔹 Try importing LLM
try:
    from langchain_openai import ChatOpenAI
    llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
except:
    llm = None


# =========================
# 1️⃣ EXTRACT INTERACTION
# =========================
def extract_interaction(text):
    try:
        if llm:
            prompt = f"""
Extract the following details from text:
- hcp_name
- topics

Return STRICT JSON like:
{{"hcp_name": "...", "topics": "..."}}

Text: {text}
"""
            response = llm.invoke(prompt)
            data = json.loads(response.content)

            return {
                "hcp_name": data.get("hcp_name", "Unknown"),
                "topics": data.get("topics", "")
            }

    except Exception as e:
        print("⚠️ LLM extract failed, fallback used:", e)

    # 🔥 FALLBACK
    name = "Unknown"
    topics = text

    words = text.split()
    for i, w in enumerate(words):
        if w.lower().startswith("dr") and i + 1 < len(words):
            name = f"{w} {words[i+1]}"
            break

    return {
        "hcp_name": name,
        "topics": topics
    }


# =========================
# 2️⃣ SENTIMENT TOOL
# =========================
def sentiment_tool(text):
    try:
        if llm:
            prompt = f"""
Classify sentiment strictly as ONE word:
Positive, Neutral, or Negative.

Text: {text}

Answer only one word.
"""
            response = llm.invoke(prompt)
            result = response.content.strip()

            if "Positive" in result:
                return "Positive"
            elif "Negative" in result:
                return "Negative"
            else:
                return "Neutral"

    except Exception as e:
        print("⚠️ LLM sentiment failed, fallback used:", e)

    # 🔥 FALLBACK
    text = text.lower()

    if "not interested" in text or "not happy" in text:
        return "Negative"
    elif "interested" in text:
        return "Positive"
    else:
        return "Neutral"


# =========================
# 3️⃣ FOLLOW-UP TOOL
# =========================
def followup_tool(text):
    text = text.lower()

    if "not interested" in text or "not happy" in text:
        return "Send a follow-up email to address concerns and schedule another meeting."

    elif "interested" in text:
        return "Schedule a follow-up meeting to discuss the product in detail."

    else:
        return "Send a general follow-up email."


# =========================
# 4️⃣ DATETIME TOOL
# =========================
def datetime_tool(text):
    now = datetime.now()

    return {
        "date": now.strftime("%Y-%m-%d"),
        "time": now.strftime("%H:%M")
    }


# =========================
# 5️⃣ OUTCOME TOOL
# =========================
def outcome_tool(text):
    text = text.lower()
    outcome = []

    if "interested" in text:
        outcome.append("Doctor showed interest")

    if "not interested" in text:
        outcome.append("Doctor was not interested")

    if "discussion" in text or "discussed" in text:
        outcome.append("Product discussion completed")

    if not outcome:
        return "General interaction completed."

    return ", ".join(outcome) + "."


# =========================
# 6️⃣ DB LOG TOOL
# =========================
def log_interaction_tool(db, data):
    from models import Interaction

    obj = Interaction(**data)

    db.add(obj)
    db.commit()
    db.refresh(obj)

    return obj


# =========================
# 7️⃣ EDIT TOOL
# =========================
def edit_interaction_tool(db, obj):
    # Example edit (you can customize)
    if obj.sentiment == "Negative":
        obj.follow_up = "High priority: Re-engage with doctor and address concerns."

    db.commit()
    db.refresh(obj)

    return obj