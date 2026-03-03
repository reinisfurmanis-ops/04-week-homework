import json
import os

BASE_DIR = os.path.dirname(__file__)
SHOPPING_FILE = os.path.join(BASE_DIR, "shopping.json")


def load_list():
    """Nolasa shopping.json. Ja fails neeksistē vai ir sabojāts/nekorekts encoding — atgriež []"""
    if not os.path.exists(SHOPPING_FILE):
        return []

    # 1) mēģinam UTF-8 (ar BOM atbalstu)
    try:
        with open(SHOPPING_FILE, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except (UnicodeDecodeError, json.JSONDecodeError):
        pass

    # 2) ja fails tomēr ir UTF-16 (Windows gadījums), mēģinam to
    try:
        with open(SHOPPING_FILE, "r", encoding="utf-16") as f:
            return json.load(f)
    except (UnicodeDecodeError, json.JSONDecodeError, OSError):
        return []


def save_list(items):
    """Saglabā sarakstu shopping.json failā ar json.dump()"""
    with open(SHOPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)