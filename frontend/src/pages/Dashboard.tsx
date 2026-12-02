
import { useEffect, useState } from "react";

import StatCard from "../components/dashboard/StatCard";
import ResourcesTable from "../components/dashboard/ResourcesTable";
import CostAnomalies from "../components/dashboard/CostAnomalies";

import { lazy, Suspense } from "react";

const MonthlyCostChart = lazy(
  () => import("../components/dashboard/MonthlyCostChart")
);

const EnvironmentChart = lazy(
  () => import("../components/dashboard/EnvironmentChart")
);

import {
  apiService,
  type TotalCost,
  type MonthlyCost,
  type TopResource,
  type EnvironmentCost,
  type CostVariation,
} from "../services/api";

import {
  Wallet,
  CalendarDays,
  Server,
  TrendingUp,
} from "lucide-react";

import "../styles/dashboard.css";

export default function Dashboard() {
  // Dashboard data
  const [totalCosts, setTotalCosts] = useState<TotalCost[]>([]);
  const [monthlyCosts, setMonthlyCosts] = useState<MonthlyCost[]>([]);
  const [topResources, setTopResources] = useState<TopResource[]>([]);
  const [environmentCosts, setEnvironmentCosts] =
    useState<EnvironmentCost[]>([]);
  const [variations, setVariations] = useState<CostVariation[]>([]);

  // Loading and error states
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  // Fetch dashboard data
  useEffect(() => {
    async function loadDashboard() {
      try {
        setLoading(true);
        setError(null);

        const [
          totals,
          monthly,
          resources,
          environments,
          costVariations,
        ] = await Promise.all([
          apiService.getTotalCosts(),
          apiService.getMonthlyCosts(),
          apiService.getTopResources(),
          apiService.getEnvironmentCosts(),
          apiService.getCostVariations(),
        ]);

        // Validate API response structures
        const responses = [
          { name: "total", data: totals },
          { name: "monthly", data: monthly },
          { name: "top-resources", data: resources },
          { name: "environments", data: environments },
          { name: "variations", data: costVariations },
        ];

        for (const response of responses) {
          if (!Array.isArray(response.data)) {
            throw new Error(
              `Invalid API response from /costs/${response.name}`
            );
          }
        }

        // Update dashboard state
        setTotalCosts(totals);
        setMonthlyCosts(monthly);
        setTopResources(resources);
        setEnvironmentCosts(environments);
        setVariations(costVariations);
      } catch (err) {
        console.error("Dashboard loading failed:", err);

        setError(
          err instanceof Error
            ? err.message
            : "Unable to load dashboard data."
        );
      } finally {
        setLoading(false);
      }
    }

    loadDashboard();
  }, []);

  // Loading state
  if (loading) {
    return <p>Loading FinOps dashboard...</p>;
  }

  // Error state
  if (error) {
    return <p className="dashboard-error">{error}</p>;
  }

  // Determine dashboard currency
  const currency = totalCosts[0]?.currency ?? "EUR";

  // Calculate total spending
  const totalSpending = totalCosts
    .filter((item) => item.currency === currency)
    .reduce((sum, item) => sum + item.total_cost, 0);

  // Retrieve latest monthly record
  const latestMonth = [...monthlyCosts].sort(
    (a, b) => b.month.localeCompare(a.month)
  )[0];

  const totalResources = latestMonth?.resources_count ?? 0;

  // Format monetary values
  const formatCurrency = (value: number) =>
    new Intl.NumberFormat("fr-FR", {
      style: "currency",
      currency,
      maximumFractionDigits: 2,
    }).format(value);

  return (
    <div className="dashboard">
      {/* Dashboard introduction */}
      <div className="dashboard-intro">
        <h2>Cloud Cost Overview</h2>
        <p>Monitor your Azure cloud financial performance.</p>
      </div>

      {/* KPI Cards */}
      <div className="stats-grid">
        <StatCard
          title="Total Cloud Spending"
          value={formatCurrency(totalSpending)}
          subtitle="Across all recorded periods"
          icon={Wallet}
        />

        <StatCard
          title="Latest Monthly Spending"
          value={formatCurrency(latestMonth?.total_cost ?? 0)}
          subtitle="Most recent billing period"
          icon={CalendarDays}
        />

        <StatCard
          title="Active Resources"
          value={String(totalResources)}
          subtitle="Resources in latest period"
          icon={Server}
        />

        <StatCard
          title="Cost Increases"
          value={String(variations.length)}
          subtitle="Detected increase records"
          icon={TrendingUp}
        />
      </div>

      {/* Analytics Charts */}
    <Suspense
    fallback={
        <div className="charts-loading">
        Loading analytics charts...
        </div>
    }
    >
    <div className="charts-grid">
        <MonthlyCostChart data={monthlyCosts} />
        <EnvironmentChart data={environmentCosts} />
    </div>
    </Suspense>

      {/* Cloud Resources Table */}
      <ResourcesTable
        data={topResources}
        formatCurrency={formatCurrency}
      />

      {/* Cost Anomaly Detection */}
      <CostAnomalies data={variations} />
    </div>
  );
}
