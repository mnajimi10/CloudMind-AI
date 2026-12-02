import { Outlet, useLocation } from "react-router-dom";
import Sidebar from "./Sidebar";
import Header from "./Header";

const pageInformation: Record<
  string,
  { title: string; description: string }
> = {
  "/": {
    title: "Dashboard",
    description: "Monitor and analyze your cloud spending."
  },
  "/chat": {
    title: "AI Assistant",
    description: "Ask questions about your cloud infrastructure."
  },
  "/settings": {
    title: "Settings",
    description: "Manage your workspace configuration."
  }
};

export default function AppLayout() {
  const location = useLocation();

  const page =
    pageInformation[location.pathname] ?? pageInformation["/"];

  return (
    <div className="app-layout">
      <Sidebar />

      <main className="main-content">
        <Header
          title={page.title}
          description={page.description}
        />

        <section className="page-content">
          <Outlet />
        </section>
      </main>
    </div>
  );
}