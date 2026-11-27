import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

export default function Header() {
  const [q, setQ] = useState("");
  const navigate = useNavigate();

  const search = (e) => {
    e.preventDefault();
    navigate(q.trim() ? `/?q=${encodeURIComponent(q.trim())}` : "/");
  };

  return (
    <header className="header">
      <Link to="/" className="logo">cartly</Link>
      <form className="search" onSubmit={search} role="search">
        <input
          value={q}
          onChange={(e) => setQ(e.target.value)}
          placeholder="Search products"
          aria-label="Search products"
        />
        <button type="submit">Search</button>
      </form>
      <nav className="nav">
        <Link to="/orders">Returns &amp; Orders</Link>
      </nav>
    </header>
  );
}
