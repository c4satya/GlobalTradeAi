import { useState } from "react";
import api from "../api/client";

export default function CopilotPage() {

  const [question, setQuestion] = useState("");
  const [response, setResponse] = useState("");

  const askCopilot = async () => {
    const res = await api.post("/copilot/ask", { question });
    setResponse(res.data.answer);
  };

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold">AI Trade Copilot</h1>

      <textarea
        className="w-full border p-2"
        placeholder="Ask about licenses, duty, shipping..."
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={askCopilot} className="btn-primary mt-3">
        Ask AI
      </button>

      <div className="mt-6 bg-gray-100 p-4 rounded">
        {response}
      </div>
    </div>
  );
}
