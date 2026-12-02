import { Bell, Search, UserCircle } from "lucide-react";

interface HeaderProps {
  title: string;
  description: string;
}

export default function Header({
  title,
  description
}: HeaderProps) {
  return (
    <header className="header">
      <div>
        <h1>{title}</h1>
        <p>{description}</p>
      </div>

      <div className="header-actions">
        <button
          className="icon-button"
          aria-label="Search"
          type="button"
        >
          <Search size={19} />
        </button>

        <button
          className="icon-button"
          aria-label="Notifications"
          type="button"
        >
          <Bell size={19} />
        </button>

        <div className="user-profile">
          <UserCircle size={27} />
          <span>Admin</span>
        </div>
      </div>
    </header>
  );
}