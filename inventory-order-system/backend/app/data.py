"""In-memory mock database. Resets every time the server restarts."""
import copy
from threading import Lock

SEED_PRODUCTS = {
    1: {"id": 1, "name": "Wireless Mouse", "price": 799.00, "stock": 25,
        "category": "Computer Accessories", "emoji": "🖱️", "rating": 4.4, "reviews": 1280,
        "description": "Ergonomic 2.4 GHz wireless mouse with silent clicks, adjustable DPI and a 12-month battery life."},
    2: {"id": 2, "name": "Mechanical Keyboard", "price": 3499.00, "stock": 10,
        "category": "Computer Accessories", "emoji": "⌨️", "rating": 4.6, "reviews": 842,
        "description": "Compact tenkeyless keyboard with hot-swappable switches and white backlighting."},
    3: {"id": 3, "name": "USB-C Hub (7-in-1)", "price": 1999.00, "stock": 15,
        "category": "Computer Accessories", "emoji": "🔌", "rating": 4.2, "reviews": 530,
        "description": "HDMI 4K, two USB-A ports, SD and microSD readers and 100W power pass-through."},
    4: {"id": 4, "name": "27\" Monitor", "price": 15999.00, "stock": 4,
        "category": "Video & Displays", "emoji": "🖥️", "rating": 4.5, "reviews": 311,
        "description": "27-inch QHD IPS display, 75 Hz refresh rate, thin bezels and an adjustable stand."},
    5: {"id": 5, "name": "Laptop Stand", "price": 1299.00, "stock": 0,
        "category": "Home Office", "emoji": "💻", "rating": 4.3, "reviews": 205,
        "description": "Foldable aluminium stand that lifts your laptop to eye level and improves airflow."},
    6: {"id": 6, "name": "Noise Cancelling Headphones", "price": 5999.00, "stock": 12,
        "category": "Audio", "emoji": "🎧", "rating": 4.7, "reviews": 2210,
        "description": "Over-ear Bluetooth headphones with active noise cancelling and 30 hours of playback."},
    7: {"id": 7, "name": "1080p Webcam", "price": 2499.00, "stock": 8,
        "category": "Video & Displays", "emoji": "📷", "rating": 4.1, "reviews": 410,
        "description": "Full HD webcam with autofocus, a built-in dual microphone and a privacy shutter."},
    8: {"id": 8, "name": "LED Desk Lamp", "price": 999.00, "stock": 30,
        "category": "Home Office", "emoji": "💡", "rating": 4.4, "reviews": 760,
        "description": "Dimmable desk lamp with three colour temperatures and a USB charging port."},
}

# Mutated in place (never re-assigned) so every module sees the same objects.
PRODUCTS: dict[int, dict] = copy.deepcopy(SEED_PRODUCTS)
ORDERS: dict[str, dict] = {}

# One lock guards "check stock -> pay -> reduce stock" so two simultaneous
# orders can never oversell the same item.
STORE_LOCK = Lock()


def reset() -> None:
    """Restore the seed data. Used by the automated tests."""
    PRODUCTS.clear()
    PRODUCTS.update(copy.deepcopy(SEED_PRODUCTS))
    ORDERS.clear()
