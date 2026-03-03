import json
import os

BASE_DIR = os.path.dirname(__file__)
SHOPPING_FILE = os.path.join(BASE_DIR, "shopping.json")
PRICES_FILE = os.path.join(BASE_DIR, "prices.json")


def load_list():
    if not os.path.exists(SHOPPING_FILE):
        return []

    try:
        with open(SHOPPING_FILE, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except (UnicodeDecodeError, json.JSONDecodeError):
        pass

    try:
        with open(SHOPPING_FILE, "r", encoding="utf-16") as f:
            return json.load(f)
    except (UnicodeDecodeError, json.JSONDecodeError, OSError):
        return []


def save_list(items):
    with open(SHOPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)


def load_prices():
    if not os.path.exists(PRICES_FILE):
        return {}

    try:
        with open(PRICES_FILE, "r", encoding="utf-8-sig") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except (UnicodeDecodeError, json.JSONDecodeError):
        pass

    try:
        with open(PRICES_FILE, "r", encoding="utf-16") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except (UnicodeDecodeError, json.JSONDecodeError, OSError):
        return {}


def save_prices(prices: dict):
    with open(PRICES_FILE, "w", encoding="utf-8") as f:
        json.dump(prices, f, indent=2, ensure_ascii=False)


def get_price(name: str):
    prices = load_prices()
    return prices.get(name)


def set_price(name: str, price: float):
    prices = load_prices()
    prices[name] = price
    save_prices(prices)