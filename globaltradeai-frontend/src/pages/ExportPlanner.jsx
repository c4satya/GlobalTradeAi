import { useState } from "react";
//import api from "../client";

export default function ExportPlanner() {

  const [form, setForm] = useState({
    product_description: "",
    destination_country: "",
    quantity: 0,
    product_cost: 0
  });

  const [result, setResult] = useState(null);

  // const handleSubmit = async () => {
  //   const res = await api.post("/onboarding", form);
  //   setResult(res.data);
  // };

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold">Export Planner</h1>

      <input
        placeholder="Product description"
        className="input"
        onChange={(e) => setForm({...form, product_description: e.target.value})}
      />

      <input
        placeholder="Destination country"
        className="input"
        onChange={(e) => setForm({...form, destination_country: e.target.value})}
      />

      <button onClick={handleSubmit} className="btn-primary">
        Analyze Export
      </button>

      {result && (
        <div className="mt-6 bg-white shadow p-4 rounded">
          <p><b>HS Code:</b> {result.hs_code}</p>
          <p><b>Risk Score:</b> {result.risk_score}</p>
          <p><b>Total Cost:</b> {result.cost_estimate.total_estimated_cost}</p>
          <p><b>Estimated Time:</b> {result.time_estimate} days</p>
        </div>
      )}
    </div>
  );
}
