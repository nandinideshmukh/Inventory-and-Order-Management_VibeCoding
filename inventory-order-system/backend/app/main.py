from pathlib import Path

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.exceptions import HTTPException as StarletteHTTPException

from .routers import orders, products

app = FastAPI(title="Inventory & Order Management", version="2.0.0")

app.add_middleware(CORSMiddleware, allow_origins=["*"],
                   allow_methods=["*"], allow_headers=["*"])

app.include_router(products.router, prefix="/api")
app.include_router(orders.router, prefix="/api")


class SPAStaticFiles(StaticFiles):
    """Serve the React build; unknown paths (e.g. /product/3) fall back to index.html."""

    async def get_response(self, path, scope):
        try:
            return await super().get_response(path, scope)
        except StarletteHTTPException as exc:
            if exc.status_code == 404:
                return await super().get_response("index.html", scope)
            raise


# After `npm run build` the React app lives in frontend/dist and is served at "/".
DIST_DIR = Path(__file__).resolve().parents[2] / "frontend" / "dist"
if DIST_DIR.exists():
    app.mount("/", SPAStaticFiles(directory=DIST_DIR, html=True), name="frontend")
