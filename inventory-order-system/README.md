# Cartly: Inventory & Order Management (mock data)

FastAPI backend + React (Vite) storefront. Data and payments are mock and in memory;
restarting the server resets stock and orders.

## Run the backend
```bash
cd backend
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn app.main:app --reload                     # http://localhost:8000/docs
```

## Run the tests
```bash
cd backend
pytest -v
```

## Run the frontend

**Development** (hot reload, needs the backend running on port 8000):
```bash
cd frontend
npm install
npm run dev                                       # http://localhost:5173
```

**Production-style** (FastAPI serves the built React app on one port):
```bash
cd frontend && npm install && npm run build
cd ../backend && uvicorn app.main:app             # http://localhost:8000
```

## Pages
| URL | Page |
|---|---|
| `/` | Product grid, search, category filter |
| `/product/:id` | Product page with buy box (quantity, payment, Buy Now) |
| `/orders/:orderId` | Order confirmation |
| `/orders` | Order history |

## API
| Method | Path | Purpose |
|---|---|---|
| GET | /api/products | List products |
| GET | /api/products/{id} | Product details |
| POST | /api/orders | Place an order |
| GET | /api/orders | List orders (newest first) |
| GET | /api/orders/{id} | Order details |
