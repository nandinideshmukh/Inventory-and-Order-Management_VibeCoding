import { Link } from "react-router-dom";
import { getOrders, useAsync } from "../api.js";
import { formatDate, money } from "../utils.js";

export default function Orders() {
  const { data, error, loading } = useAsync(getOrders);

  if (loading) return <div className="page"><p className="muted">Loading orders…</p></div>;
  if (error) return <div className="page narrow"><div className="alert err">{error}</div></div>;

  return (
    <div className="page narrow">
      <h1>Your orders</h1>
      {data.length === 0 ? (
        <p className="muted">You have not placed any orders yet. <Link to="/">Start shopping</Link></p>
      ) : (
        data.map((o) => (
          <div className="panel order" key={o.order_id}>
            <div className="order-head">
              <div><span className="muted small">Order placed</span><br />{formatDate(o.created_at)}</div>
              <div><span className="muted small">Total</span><br />{money(o.total_amount)}</div>
              <div><span className="muted small">Order #</span><br /><Link to={`/orders/${o.order_id}`}>{o.order_id}</Link></div>
            </div>
            <p>
              <Link to={`/product/${o.product_id}`}><strong>{o.product_name}</strong></Link>
              {" "}× {o.quantity} <span className="muted">· {o.status}</span>
            </p>
          </div>
        ))
      )}
    </div>
  );
}
