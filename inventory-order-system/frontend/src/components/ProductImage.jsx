const TINTS = {
  "Computer Accessories": "#e8eef7",
  "Video & Displays": "#e9f3ee",
  Audio: "#f5ebf3",
  "Home Office": "#f7f0e2",
};

// Swap this for an <img src={product.image_url}> when you have real photos.
export default function ProductImage({ product, large = false }) {
  return (
    <div
      className={"pimg" + (large ? " pimg-lg" : "")}
      style={{ background: TINTS[product.category] || "#eef0f2" }}
      role="img"
      aria-label={product.name}
    >
      <span>{product.emoji}</span>
    </div>
  );
}
