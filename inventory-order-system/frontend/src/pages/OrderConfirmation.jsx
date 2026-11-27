import { Link, useLocation, useParams } from "react-router-dom";
import { getOrder, useAsync } from "../api.js";
import { formatDate, money } from "../utils.js";

export default function OrderConfirmation() {
  const { orderId } = useParams();
  const justPlaced = useLocation().state?.justPlaced;
  const { data: o, error, loading } = useAsync(() => getOrder(orderId), [orderId]);

  if (loading) return <div className="page"><p className="muted">Loading order…</p></div>;
  if (error)
    return (
      <div className="page narrow">
        <div className="alert err">{error}</div>
        <Link to="/orders">View your orders</Link>
      </div>
    );

  return (
    <div className="page narrow">
      {justPlaced && (
        <div className="alert ok">
          <strong>Order placed, thank you!</strong> Your payment was successful and your item is on its way.
        </div>
      )}
      <h1>Order {o.order_id}</h1>
      <div className="panel">
        <dl className="specs wide">
          <dt>Placed on</dt><dd>{formatDate(o.created_at)}</dd>
          <dt>Status</dt><dd>{o.status}</dd>
          <dt>Item</dt><dd><Link to={`/product/${o.product_id}`}>{o.product_name}</Link></dd>
          <dt>Quantity</dt><dd>{o.quantity}</dd>
          <dt>Price per unit</dt><dd>{money(o.unit_price)}</dd>
          <dt>Payment</dt><dd>{o.payment.method.toUpperCase()} · {o.payment.payment_id} · {o.payment.status}</dd>
          <dt>Order total</dt><dd><strong>{money(o.total_amount)}</strong></dd>
        </dl>
      </div>
      <p><Link to="/">Continue shopping</Link> · <Link to="/orders">Your orders</Link></p>
    </div>
  );
}
