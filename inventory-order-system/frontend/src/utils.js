export const money = (n) =>
  "₹" + Number(n).toLocaleString("en-IN", { minimumFractionDigits: 2, maximumFractionDigits: 2 });

export const formatDate = (iso) =>
  new Date(iso).toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });

export function stockInfo(stock) {
  if (stock === 0) return { tone: "out", label: "Currently unavailable" };
  if (stock <= 5) return { tone: "low", label: `Only ${stock} left in stock` };
  return { tone: "ok", label: "In stock" };
}
