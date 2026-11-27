import { useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import { getProduct, placeOrder, useAsync } from "../api.js";
import ProductImage from "../components/ProductImage.jsx";
import Stars from "../components/Stars.jsx";
import { money, stockInfo } from "../utils.js";

export default function ProductPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { data: product, error, loading, reload } = useAsync(() => getProduct(id), [id]);

  const [qty, setQty] = useState(1);
  const [method, setMethod] = useState("card");
  const [simulateFail, setSimulateFail] = useState(false);
  const [placing, setPlacing] = useState(false);
  const [orderError, setOrderError] = useState("");

  if (loading && !product) return <div className="page"><p className="muted">Loading…</p></div>;
  if (error)
    return (
      <div className="page narrow">
        <div className="alert err">{error}</div>
        <Link to="/">Back to all products</Link>
      </div>
    );

  const s = stockInfo(product.stock);
  const maxQty = Math.min(10, product.stock);
  const quantity = Math.min(qty, Math.max(maxQty, 1));

  const buyNow = async () => {
    setPlacing(true);
    setOrderError("");
    try {
      const order = await placeOrder({
        product_id: product.id,
        quantity,
        payment_method: method,
        simulate_payment_failure: simulateFail,
      });
      navigate(`/orders/${order.order_id}`, { state: { justPlaced: true } });
    } catch (e) {
      setOrderError(e.message);
      reload(); // stock may have changed, so refresh it
      setPlacing(false);
    }
  };

  return (
    <div className="page">
      <p className="crumbs">
        <Link to="/">Home</Link> › <Link to={`/?category=${encodeURIComponent(product.category)}`}>{product.category}</Link>
      </p>
      <div className="detail">
        <ProductImage product={product} large />

        <section className="info">
          <h1>{product.name}</h1>
          <Stars rating={product.rating} reviews={product.reviews} />
          <hr />
          <div className="price-lg">{money(product.price)}</div>
          <p className="muted small">Inclusive of all taxes. Free delivery on every order.</p>
          <h2 className="h-sm">About this item</h2>
          <p>{product.description}</p>
          <dl className="specs">
            <dt>Category</dt><dd>{product.category}</dd>
            <dt>Product ID</dt><dd>{product.id}</dd>
          </dl>
        </section>

        <aside className="buybox">
          <div className="price-md">{money(product.price)}</div>
          <div className={`stock-lg ${s.tone}`}>{s.label}</div>

          {product.stock > 0 && (
            <>
              <label>
                Quantity
                <select value={quantity} onChange={(e) => setQty(Number(e.target.value))}>
                  {Array.from({ length: maxQty }, (_, i) => i + 1).map((n) => (
                    <option key={n} value={n}>{n}</option>
                  ))}
                </select>
              </label>
              <label>
                Payment method
                <select value={method} onChange={(e) => setMethod(e.target.value)}>
                  <option value="card">Credit / Debit card</option>
                  <option value="upi">UPI</option>
                  <option value="cod">Cash on delivery</option>
                </select>
              </label>
              <div className="total">
                Total: <strong>{money(product.price * quantity)}</strong>
              </div>
              {orderError && <div className="alert err" role="alert">{orderError}</div>}
              <button className="btn buy" onClick={buyNow} disabled={placing}>
                {placing ? "Placing order…" : "Buy Now"}
              </button>
              <label className="check">
                <input type="checkbox" checked={simulateFail} onChange={(e) => setSimulateFail(e.target.checked)} />
                Demo: simulate payment failure
              </label>
            </>
          )}
          {product.stock === 0 && <p className="muted">This item is out of stock. Check back later.</p>}
        </aside>
      </div>
    </div>
  );
}
