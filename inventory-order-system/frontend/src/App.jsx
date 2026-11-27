import { Link, Route, Routes } from "react-router-dom";
import Header from "./components/Header.jsx";
import Home from "./pages/Home.jsx";
import ProductPage from "./pages/ProductPage.jsx";
import Orders from "./pages/Orders.jsx";
import OrderConfirmation from "./pages/OrderConfirmation.jsx";

function NotFound() {
  return (
    <div className="page narrow">
      <h1>Page not found</h1>
      <p><Link to="/">Go back to the store</Link></p>
    </div>
  );
}

export default function App() {
  return (
    <>
      <Header />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/product/:id" element={<ProductPage />} />
        <Route path="/orders" element={<Orders />} />
        <Route path="/orders/:orderId" element={<OrderConfirmation />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </>
  );
}
