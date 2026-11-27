export default function Stars({ rating, reviews }) {
  const full = Math.round(rating);
  return (
    <span className="stars" aria-label={`${rating} out of 5 stars`}>
      <span className="stars-icons">{"★".repeat(full)}{"☆".repeat(5 - full)}</span>
      <span className="stars-count"> {rating} · {reviews.toLocaleString("en-IN")} ratings</span>
    </span>
  );
}
