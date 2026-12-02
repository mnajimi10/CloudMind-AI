
import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
} from "recharts";

import type { EnvironmentCost } from "../../services/api";

interface Props {
  data: EnvironmentCost[];
}

const COLORS = [
  "#3b82f6",
  "#10b981",
  "#f59e0b",
  "#8b5cf6",
  "#64748b",
];

export default function EnvironmentChart({ data }: Props) {
  const currency = data[0]?.currency ?? "EUR";

  const formatCurrency = (value: number) =>
    new Intl.NumberFormat("fr-FR", {
      style: "currency",
      currency,
      maximumFractionDigits: 2,
    }).format(value);

  const chartData = data.map((item) => ({
    name: item.environment,
    value: item.total_cost,
  }));

  const totalSpending = chartData.reduce(
    (sum, item) => sum + item.value,
    0
  );

  return (
    <div className="dashboard-panel">
      <h3>Spending by Environment</h3>

      {chartData.length === 0 || totalSpending <= 0 ? (
        <p className="chart-empty">
          No environment cost data available.
        </p>
      ) : (
        <div className="chart-container">
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie
                data={chartData}
                dataKey="value"
                nameKey="name"
                innerRadius={65}
                outerRadius={95}
                paddingAngle={4}
                stroke="none"
                label={({ percent }) =>
                  `${((percent ?? 0) * 100).toFixed(1)}%`
                }
                labelLine={false}
              >
                {chartData.map((item, index) => (
                  <Cell
                    key={item.name}
                    fill={COLORS[index % COLORS.length]}
                  />
                ))}
              </Pie>

              <Tooltip
                formatter={(value) => [
                  formatCurrency(Number(value)),
                  "Spending",
                ]}
                contentStyle={{
                  backgroundColor: "#111827",
                  border: "1px solid #273244",
                  borderRadius: "8px",
                  color: "#f8fafc",
                }}
              />

              <Legend
                verticalAlign="bottom"
                iconType="circle"
                formatter={(value) => (
                  <span style={{ color: "#94a3b8", fontSize: 12 }}>
                    {value}
                  </span>
                )}
              />

              <text
                x="50%"
                y="45%"
                textAnchor="middle"
                dominantBaseline="middle"
                fill="#94a3b8"
                fontSize="12"
              >
                Total spending
              </text>

              <text
                x="50%"
                y="54%"
                textAnchor="middle"
                dominantBaseline="middle"
                fill="#f8fafc"
                fontSize="17"
                fontWeight="600"
              >
                {formatCurrency(totalSpending)}
              </text>
            </PieChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  );
}
