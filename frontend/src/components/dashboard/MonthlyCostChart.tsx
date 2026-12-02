
import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";

import type { MonthlyCost } from "../../services/api";

interface Props {
  data: MonthlyCost[];
}

export default function MonthlyCostChart({ data }: Props) {
  const currency = data[0]?.currency ?? "EUR";

  const formatCurrency = (value: number) =>
    new Intl.NumberFormat("fr-FR", {
      style: "currency",
      currency,
      maximumFractionDigits: 2,
    }).format(value);

  const formatMonth = (month: string) => {
    const date = new Date(`${month.slice(0, 7)}-01T00:00:00`);

    return new Intl.DateTimeFormat("en-US", {
      month: "short",
      year: "numeric",
    }).format(date);
  };

  const chartData = [...data]
    .sort((a, b) => a.month.localeCompare(b.month))
    .map((item) => ({
      month: item.month,
      cost: item.total_cost,
    }));

  return (
    <div className="dashboard-panel">
      <h3>Monthly Cloud Spending</h3>

      {chartData.length === 0 ? (
        <p className="chart-empty">
          No monthly cost data available.
        </p>
      ) : (
        <div className="chart-container">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart
              data={chartData}
              margin={{
                top: 10,
                right: 15,
                left: 10,
                bottom: 5,
              }}
            >
              <CartesianGrid
                strokeDasharray="3 3"
                stroke="#273244"
                vertical={false}
              />

              <XAxis
                dataKey="month"
                tickFormatter={formatMonth}
                stroke="#94a3b8"
                tick={{ fontSize: 12 }}
                axisLine={false}
                tickLine={false}
              />

              <YAxis
                stroke="#94a3b8"
                tick={{ fontSize: 11 }}
                tickFormatter={(value: number) =>
                  `${new Intl.NumberFormat("fr-FR", {
                    notation: "compact",
                    maximumFractionDigits: 1,
                  }).format(value)} €`
                }
                axisLine={false}
                tickLine={false}
              />

              <Tooltip
                labelFormatter={(label) =>
                  formatMonth(String(label))
                }
                formatter={(value) => [
                  formatCurrency(Number(value)),
                  "Monthly spending",
                ]}
                contentStyle={{
                  backgroundColor: "#111827",
                  border: "1px solid #273244",
                  borderRadius: "8px",
                  color: "#f8fafc",
                  padding: "10px 14px",
                }}
                labelStyle={{
                  color: "#94a3b8",
                  marginBottom: "5px",
                }}
              />

              <Bar
                dataKey="cost"
                name="Monthly spending"
                fill="#3b82f6"
                radius={[6, 6, 0, 0]}
                maxBarSize={55}
                activeBar={{ fill: "#60a5fa" }}
              />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  );
}
