
import { useMemo, useState } from "react";
import { Search, ArrowUpDown } from "lucide-react";

import type { TopResource } from "../../services/api";

interface Props {
  data: TopResource[];
  formatCurrency: (value: number) => string;
}

export default function ResourcesTable({
  data,
  formatCurrency,
}: Props) {
  const [search, setSearch] = useState("");
  const [sortDescending, setSortDescending] = useState(true);

  const filteredResources = useMemo(() => {
    const normalizedSearch = search.toLowerCase().trim();

    return [...data]
      .filter((resource) =>
        [
          resource.resource_name,
          resource.service_name ?? "",
          resource.region ?? "",
        ]
          .join(" ")
          .toLowerCase()
          .includes(normalizedSearch)
      )
      .sort((a, b) =>
        sortDescending
          ? b.total_cost - a.total_cost
          : a.total_cost - b.total_cost
      );
  }, [data, search, sortDescending]);

  return (
    <div className="dashboard-panel">
      <div className="resources-header">
        <div>
          <h3>Top Cloud Resources</h3>
          <p className="resources-count">
            {filteredResources.length} resource(s) found
          </p>
        </div>

        <div className="resources-actions">
          <div className="resources-search">
            <Search size={16} />
            <input
              type="search"
              placeholder="Search resources..."
              value={search}
              onChange={(event) => setSearch(event.target.value)}
            />
          </div>

          <button
            type="button"
            className="sort-button"
            onClick={() => setSortDescending((previous) => !previous)}
          >
            <ArrowUpDown size={16} />
            {sortDescending ? "Highest cost" : "Lowest cost"}
          </button>
        </div>
      </div>

      <div className="table-wrapper">
        <table>
          <thead>
            <tr>
              <th>Resource</th>
              <th>Service</th>
              <th>Region</th>
              <th>Total Cost</th>
            </tr>
          </thead>

          <tbody>
            {filteredResources.length > 0 ? (
              filteredResources.map((resource) => (
                <tr key={resource.resource_id}>
                  <td className="resource-name">
                    {resource.resource_name}
                  </td>

                  <td>
                    <span className="service-badge">
                      {resource.service_name ?? "Unknown"}
                    </span>
                  </td>

                  <td>{resource.region ?? "-"}</td>

                  <td className="resource-cost">
                    {formatCurrency(resource.total_cost)}
                  </td>
                </tr>
              ))
            ) : (
              <tr>
                <td colSpan={4} className="table-empty">
                  No resources found.
                </td>
              </tr>
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
