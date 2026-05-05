import { useState } from "react";
import axios from "axios";

export default function App(){
  const [text,setText]=useState("");
  const [data,setData]=useState(null);

  const send=async()=>{
    const res=await axios.post("http://localhost:8000/ai-log",{text});
    setData(res.data);
  };

  return (
    <div style={{padding:20}}>
      <h2>AI CRM</h2>
      <textarea onChange={e=>setText(e.target.value)} />
      <button onClick={send}>Send</button>
      {data && <pre>{JSON.stringify(data,null,2)}</pre>}
    </div>
  );
}
