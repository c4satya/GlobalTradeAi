import { PieChart, Pie, Cell } from "recharts";

export default function RiskPanel({ risk }) {

  const data = [
    { name: "Safe", value: 100 - risk },
    { name: "Risk", value: risk }
  ];

  return (
    <div className="bg-white p-4 rounded shadow">
      <h2>Risk Score</h2>
      <PieChart width={200} height={200}>
        <Pie data={data} dataKey="value" outerRadius={80}>
          <Cell fill="#22c55e" />
          <Cell fill="#ef4444" />
        </Pie>
      </PieChart>
    </div>
  );
}
