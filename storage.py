import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
PRODUCTS_FILE = os.path.join(DATA_DIR, "products.json")
CATEGORIES_FILE = os.path.join(DATA_DIR, "categories.json")

def _ensure_file(filepath: str):
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(filepath):
        with open(filepath, "w") as f:
            json.dump([], f)

def load_categories() -> list[dict]:
    _ensure_file(CATEGORIES_FILE)
    with open(CATEGORIES_FILE, "r") as f:
        return json.load(f)

def save_categories(categories: list[dict]):
    with open(CATEGORIES_FILE, "w") as f:
        json.dump(categories, f, indent=2)

def load_products() -> list[dict]:
    _ensure_file(PRODUCTS_FILE)
    with open(PRODUCTS_FILE, "r") as f:
        return json.load(f)


def save_products(products: list[dict]):
    with open(PRODUCTS_FILE, "w") as f:
        json.dump(products, f, indent=2)

def get_next_id(items: list [dict]) -> int:
    if not items:
        return 1
    return max(item["id"] for item in items) + 1

