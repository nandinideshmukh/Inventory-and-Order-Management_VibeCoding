import { Link } from "react-router-dom";
import ProductImage from "./ProductImage.jsx";
import Stars from "./Stars.jsx";
import { money, stockInfo } from "../utils.js";

export default function ProductCard({ product }) {
  const s = stockInfo(product.stock);
  return (
    <Link to={`/product/${product.id}`} className="card">
      <ProductImage product={product} />
      <h3 className="card-title">{product.name}</h3>
      <Stars rating={product.rating} reviews={product.reviews} />
      <div className="card-price">{money(product.price)}</div>
      <div className={`stock ${s.tone}`}>{s.label}</div>
    </Link>
  );
}
