import { useSearchParams } from "react-router-dom";
import { getProducts, useAsync } from "../api.js";
import ProductCard from "../components/ProductCard.jsx";

export default function Home() {
  const [params, setParams] = useSearchParams();
  const q = (params.get("q") || "").toLowerCase();
  const category = params.get("category") || "All";
  const { data, error, loading, reload } = useAsync(getProducts);

  if (loading) return <div className="page"><p className="muted">Loading products…</p></div>;
  if (error)
    return (
      <div className="page">
        <div className="alert err">{error}</div>
        <button className="btn" onClick={reload}>Try again</button>
      </div>
    );

  const categories = ["All", ...new Set(data.map((p) => p.category))];
  const shown = data.filter(
    (p) =>
      (category === "All" || p.category === category) &&
      (!q || (p.name + " " + p.description + " " + p.category).toLowerCase().includes(q))
  );

  const pickCategory = (c) => {
    const next = new URLSearchParams(params);
    c === "All" ? next.delete("category") : next.set("category", c);
    setParams(next);
  };

  return (
    <>
      <div className="subnav">
        {categories.map((c) => (
          <button key={c} className={c === category ? "active" : ""} onClick={() => pickCategory(c)}>
            {c}
          </button>
        ))}
      </div>
      <div className="page">
        <h1 className="results">
          {q ? `Results for “${params.get("q")}”` : category === "All" ? "All products" : category}
          <span className="muted"> · {shown.length} item{shown.length === 1 ? "" : "s"}</span>
        </h1>
        {shown.length === 0 ? (
          <p className="muted">No products match your search. Try a different word or category.</p>
        ) : (
          <div className="grid">
            {shown.map((p) => <ProductCard key={p.id} product={p} />)}
          </div>
        )}
      </div>
    </>
  );
}
