# 🚀 AI-Powered CRM Interaction Logger

An intelligent CRM assistant that automatically converts unstructured doctor interaction notes into structured data using AI + LangGraph.

---

## 📌 Overview

This project helps medical representatives log HCP (Healthcare Professional) interactions efficiently.

Instead of manually filling forms, users can simply type a natural sentence like:

> "Met Dr Reddy, discussed diabetes medicine, he was interested"

The system automatically extracts:

* Doctor Name 👨‍⚕️
* Topics Discussed 💊
* Sentiment 😊😐😞
* Follow-up Actions 📩
* Date & Time 📅
* Outcomes 📊

---

## 🧠 Key Features

* ✅ AI-powered data extraction
* ✅ Sentiment analysis (LLM + fallback logic)
* ✅ Automatic follow-up generation
* ✅ Date & time detection
* ✅ Outcome summarization
* ✅ LangGraph-based tool orchestration
* ✅ SQLite database storage
* ✅ Clean CRM-style UI (React)
* ✅ Fault-tolerant design (fallback if AI fails)

---

## 🏗️ Architecture

```
Frontend (React)
        ↓
FastAPI Backend
        ↓
LangGraph Agent
        ↓
Tool Pipeline
(extract → sentiment → followup → datetime → outcome)
        ↓
Database (SQLite)
```

---

## ⚙️ Tech Stack

### Frontend

* React.js
* Axios
* CSS

### Backend

* FastAPI
* LangGraph
* LangChain
* OpenAI API (optional)

### Database

* SQLite
* SQLAlchemy ORM

---

## 🧰 Tools Used (LangGraph)

| Tool Name           | Purpose                      |
| ------------------- | ---------------------------- |
| extract_interaction | Extract doctor name & topics |
| sentiment_tool      | Detect sentiment             |
| followup_tool       | Generate follow-up action    |
| datetime_tool       | Add date & time              |
| outcome_tool        | Generate outcomes            |
| log_interaction     | Save to DB                   |
| edit_interaction    | Modify before saving         |

---

## 🔄 Workflow

1. User enters interaction text
2. LangGraph executes nodes sequentially:

   * Extract details
   * Analyze sentiment
   * Generate follow-up
   * Add date/time
   * Generate outcome
3. Data is saved to database
4. UI auto-populates form

---

## 🛡️ Fallback Mechanism

If OpenAI API fails (quota/network issues):

* System switches to rule-based logic
* Ensures app never crashes
* Maintains basic functionality

---

## 📸 Demo

👉 Example Input:

```
Met Dr Reddy, discussed diabetes medicine, he was interested
```

👉 Output:

* HCP Name: Dr Reddy
* Topics: Diabetes Medicine
* Sentiment: Positive
* Follow-up: Schedule next meeting
* Date & Time: Auto-generated
* Outcomes: Product discussion completed

---

## 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/ai-crm.git
cd ai-crm
```

---

### 2. Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows

pip install -r requirements.txt
```

---

### 3. Run Backend

```bash
uvicorn main:app --reload
```

---

### 4. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

---

## 🔑 Optional: OpenAI Setup

Create `.env` file in backend:

```
OPENAI_API_KEY=your_api_key_here
```

---

## 🗄️ Database

SQLite is used by default.

If schema changes:

* Delete `crm.db`
* Restart backend to recreate tables

---

## 📊 Future Improvements

* 🔹 Interaction history dashboard
* 🔹 Voice input (Speech-to-text)
* 🔹 Multi-user login system
* 🔹 Smart date parsing ("next Monday")
* 🔹 Deployment (Vercel + Render)

---

## 👨‍💻 Author

**Akshay Nath**
B.Tech Student | Full Stack + AI Developer

---

## 💡 Key Learning

* LangGraph for multi-step AI workflows
* Handling LLM failures with fallback logic
* Full-stack integration (React + FastAPI)
* Building real-world AI applications

---

## ⭐ Conclusion

This project demonstrates how AI can automate CRM workflows by transforming natural language into structured business data efficiently and reliably.

---
