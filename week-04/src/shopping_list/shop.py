import sys
from storage import load_list, save_list
from utils import calc_line_total, calc_grand_total, count_units


def print_usage():
    print("Lietošana:")
    print("  python shop.py add <Nosaukums> <Daudzums> <CenaParVienību>")
    print("  python shop.py list")
    print("  python shop.py total")
    print("  python shop.py clear")


def parse_positive_int(value: str):
    try:
        n = int(value)
    except ValueError:
        return None
    return n if n > 0 else None


def parse_positive_float(value: str):
    try:
        x = float(value)
    except ValueError:
        return None
    return x if x > 0 else None


def cmd_add(name: str, qty_str: str, price_str: str):
    qty = parse_positive_int(qty_str)
    if qty is None:
        print("Kļūda: daudzumam jābūt pozitīvam veselam skaitlim, piem., 3")
        return

    price = parse_positive_float(price_str)
    if price is None:
        print("Kļūda: cenai jābūt pozitīvam skaitlim, piem., 1.20")
        return

    items = load_list()
    item = {"name": name, "qty": qty, "price": price}
    items.append(item)
    save_list(items)

    line_total = calc_line_total(item)
    print(f"✓ Pievienots: {name} × {qty} ({price:.2f} EUR/gab.) = {line_total:.2f} EUR")


def cmd_list():
    items = load_list()
    print("Iepirkumu saraksts:")
    if not items:
        print("(tukšs)")
        return

    for i, item in enumerate(items, start=1):
        name = item.get("name", "")
        qty = int(item.get("qty", 0))
        price = float(item.get("price", 0))
        line_total = calc_line_total(item)
        print(f"{i}. {name} × {qty} — {price:.2f} EUR/gab. — {line_total:.2f} EUR")


def cmd_total():
    items = load_list()
    grand = calc_grand_total(items)
    units = count_units(items)
    print(f"Kopā: {grand:.2f} EUR ({units} vienības, {len(items)} produkti)")


def cmd_clear():
    save_list([])
    print("✓ Saraksts notīrīts.")


def main():
    if len(sys.argv) < 2:
        print_usage()
        return

    cmd = sys.argv[1].lower()

    if cmd == "add":
        if len(sys.argv) < 5:
            print("Kļūda: add vajag <Nosaukums> <Daudzums> <CenaParVienību>")
            print_usage()
            return
        cmd_add(sys.argv[2], sys.argv[3], sys.argv[4])

    elif cmd == "list":
        cmd_list()

    elif cmd == "total":
        cmd_total()

    elif cmd == "clear":
        cmd_clear()

    else:
        print(f"Kļūda: nezināma komanda '{cmd}'.")
        print_usage()


if __name__ == "__main__":
    main()