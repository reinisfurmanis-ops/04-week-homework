import sys
from storage import load_list, save_list


def print_usage():
    print("Lietošana:")
    print("  python shop.py add <Nosaukums> <Cena>")
    print("  python shop.py list")
    print("  python shop.py total")
    print("  python shop.py clear")


def parse_price(value: str):
    try:
        price = float(value)
    except ValueError:
        return None
    if price <= 0:
        return None
    return price


def cmd_add(name: str, price_str: str):
    price = parse_price(price_str)
    if price is None:
        print("Kļūda: cena jābūt pozitīvam skaitlim, piem., 1.20")
        return

    items = load_list()
    items.append({"name": name, "price": price})
    save_list(items)
    print(f"✓ Pievienots: {name} ({price:.2f} EUR)")


def cmd_list():
    items = load_list()
    print("Iepirkumu saraksts:")
    if not items:
        print("(tukšs)")
        return
    for i, item in enumerate(items, start=1):
        print(f"{i}. {item.get('name','')} — {float(item.get('price',0)):.2f} EUR")


def cmd_total():
    items = load_list()
    total = sum(float(i.get("price", 0)) for i in items)
    print(f"Kopā: {total:.2f} EUR ({len(items)} produkti)")


def cmd_clear():
    save_list([])
    print("✓ Saraksts notīrīts.")


def main():
    if len(sys.argv) < 2:
        print_usage()
        return

    cmd = sys.argv[1].lower()

    if cmd == "add":
        if len(sys.argv) < 4:
            print("Kļūda: add vajag <Nosaukums> <Cena>")
            print_usage()
            return
        cmd_add(sys.argv[2], sys.argv[3])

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