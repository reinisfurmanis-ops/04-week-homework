def calc_line_total(item: dict) -> float:
    qty = int(item.get("qty", 0))
    price = float(item.get("price", 0))
    return qty * price


def calc_grand_total(items: list[dict]) -> float:
    return sum(calc_line_total(i) for i in items)


def count_units(items: list[dict]) -> int:
    return sum(int(i.get("qty", 0)) for i in items)