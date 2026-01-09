import { useState } from "react";

function App() {
  const [result, setResult] = useState([]);

  async function runComparison() {
    const response = await fetch("http://127.0.0.1:8000/compare", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        budget: "low",
        traffic: "high",
        ops_team: false,
        latency_sensitive: true
      })
    });

    const data = await response.json();
    setResult(data.comparison);
  }

  return (
    <div style={{ padding: "24px", fontFamily: "Arial" }}>
      <h1>Cloud Decision Comparison Tool</h1>
      <button onClick={runComparison}>Compare Options</button>

      {result.map((item, index) => (
        <div key={index} style={{ border: "1px solid #ccc", marginTop: "16px", padding: "12px" }}>
          <h3>{item.option} (Score: {item.score})</h3>

          <strong>Why choose:</strong>
          <ul>
            {item.strengths.map((s, i) => (
              <li key={i}>{s}</li>
            ))}
          </ul>

          <strong>Trade-offs:</strong>
          <ul>
            {item.tradeoffs.map((t, i) => (
              <li key={i}>{t}</li>
            ))}
          </ul>
        </div>
      ))}
    </div>
  );
}

export default App;
