
import { AlertTriangle, TrendingUp } from "lucide-react";

import type { CostVariation } from "../../services/api";

interface Props {
  data: CostVariation[];
}

export default function CostAnomalies({ data }: Props) {
  const formatCurrency = (value: number, currency: string) =>
    new Intl.NumberFormat("fr-FR", {
      style: "currency",
      currency,
      maximumFractionDigits: 2,
    }).format(value);

  const anomalies = [...data].sort(
    (a, b) =>
      (b.percentage_change ?? 0) - (a.percentage_change ?? 0)
  );

  return (
    <div className="dashboard-panel anomalies-panel">
      <div className="anomalies-header">
        <div>
          <h3>Cost Anomaly Detection</h3>
          <p>Services with detected cost increases</p>
        </div>

        <div className="anomalies-icon">
          <AlertTriangle size={20} />
        </div>
      </div>

      {anomalies.length === 0 ? (
        <p className="chart-empty">
          No cost increases detected.
        </p>
      ) : (
        <div className="anomalies-list">
          {anomalies.map((item, index) => (
            <div
              className="anomaly-item"
              key={`${item.service_name}-${item.month}-${index}`}
            >
              <div className="anomaly-main">
                <div className="anomaly-service">
                  <TrendingUp size={17} />
                  <div>
                    <strong>{item.service_name}</strong>
                    <span>{item.month.slice(0, 7)}</span>
                  </div>
                </div>

                <div className="anomaly-percentage">
                  +{(item.percentage_change ?? 0).toFixed(2)}%
                </div>
              </div>

              <div className="anomaly-details">
                <div>
                  <span>Previous cost</span>
                  <strong>
                    {item.previous_cost == null
                      ? "-"
                      : formatCurrency(item.previous_cost, item.currency)}
                  </strong>
                </div>

                <div>
                  <span>Current cost</span>
                  <strong>
                    {formatCurrency(item.total_cost, item.currency)}
                  </strong>
                </div>

                <div>
                  <span>Cost difference</span>
                  <strong className="anomaly-increase">
                    {item.difference == null
                      ? "-"
                      : `+${formatCurrency(item.difference, item.currency)}`}
                  </strong>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
