import { useState } from "react";
import axios from "axios";
import "./index.css";

function App() {
  const [text, setText] = useState("");
  const [data, setData] = useState({});
  const [loading, setLoading] = useState(false);

  const generate = async () => {
    if (!text) return;

    setLoading(true);

    try {
      const res = await axios.post("http://127.0.0.1:8000/ai-log", {
        text,
      });

      if (res.data.error) {
        alert(res.data.error);
      } else {
        setData(res.data);
      }
    } catch (e) {
      console.error(e.response?.data || e.message);
      alert("Backend error");
    }

    setLoading(false);
  };

  return (
    <div className="crm-container">

      {/* LEFT PANEL */}
      <div className="form-panel">
        <h2>📋 Log HCP Interaction</h2>

        {/* HCP */}
        <div className="form-group">
          <label>HCP Name</label>
          <input value={data?.hcp_name || ""} readOnly />
        </div>

        {/* Row */}
        <div className="row">

          <div className="form-group">
            <label>Interaction Type</label>
            <select>
              <option>Meeting</option>
              <option>Call</option>
            </select>
          </div>

          {/* ✅ DATE FIXED */}
          <div className="form-group">
            <label>Date</label>
            <input
              type="date"
              value={data?.date || ""}
              readOnly
            />
          </div>

          {/* ✅ TIME FIXED */}
          <div className="form-group">
            <label>Time</label>
            <input
              type="time"
              value={data?.time || ""}
              readOnly
            />
          </div>

        </div>

        {/* Topics */}
        <div className="form-group">
          <label>Topics Discussed</label>
          <textarea value={data?.topics || ""} readOnly />
        </div>

        {/* Sentiment */}
        <div className="form-group">
          <label>Sentiment</label>
          <div className="radio">
            <label>
              <input type="radio" checked={data?.sentiment === "Positive"} readOnly />
              Positive
            </label>
            <label>
              <input type="radio" checked={data?.sentiment === "Neutral"} readOnly />
              Neutral
            </label>
            <label>
              <input type="radio" checked={data?.sentiment === "Negative"} readOnly />
              Negative
            </label>
          </div>
        </div>

        {/* Outcomes */}
        <div className="form-group">
          <label>Outcomes</label>
          <textarea value={data?.outcomes || ""} readOnly />
        </div>

        {/* Follow-up */}
        <div className="form-group">
          <label>Follow-up Actions</label>
          <textarea value={data?.follow_up || ""} readOnly />
        </div>

        {/* Tools */}
        <div className="tools-box">
          <h4>⚙️ Tools Used</h4>
          <ul>
            {data?.tools_used?.map((t, i) => (
              <li key={i}>{t}</li>
            ))}
          </ul>
        </div>

        <button className="save-btn">Save Interaction</button>
      </div>

      {/* RIGHT PANEL */}
      <div className="ai-panel">
        <h3>💬 AI Assistant</h3>

        <div className="chat-box">
          <textarea
            placeholder='e.g. "Met Dr Reddy, discussed diabetes medicine..."'
            value={text}
            onChange={(e) => setText(e.target.value)}
          />
        </div>

        <button onClick={generate} disabled={loading}>
          {loading ? "Processing..." : "Generate"}
        </button>
      </div>

    </div>
  );
}

export default App;