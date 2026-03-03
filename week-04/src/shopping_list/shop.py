import sys
from storage import load_list, save_list, get_price, set_price
from utils import calc_line_total, calc_grand_total, count_units


def print_usage():
    print("Lietošana:")
    print("  python shop.py add <Nosaukums> <Daudzums> [CenaParVienību]")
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


def ask_choice_am() -> str:
    """Atgriež 'a' vai 'm' (case-insensitive)."""
    while True:
        choice = input("[A]kceptēt / [M]ainīt? > ").strip().lower()
        if choice in ("a", "m"):
            return choice
        print("Kļūda: ievadi A vai M.")


def ask_price(prompt: str) -> float:
    while True:
        s = input(prompt).strip()
        price = parse_positive_float(s)
        if price is None:
            print("Kļūda: cenai jābūt pozitīvam skaitlim, piem., 1.80")
            continue
        return price


def cmd_add(args: list[str]):
    # add <name> <qty> [price]
    if len(args) < 2:
        print("Kļūda: add vajag vismaz <Nosaukums> <Daudzums>")
        print_usage()
        return

    name = args[0]
    qty = parse_positive_int(args[1])
    if qty is None:
        print("Kļūda: daudzumam jābūt pozitīvam veselam skaitlim, piem., 3")
        return

    # Cena var būt padota kā 3. arguments
    price = None
    if len(args) >= 3:
        price = parse_positive_float(args[2])
        if price is None:
            print("Kļūda: cenai jābūt pozitīvam skaitlim, piem., 1.20")
            return
        # ja lietotājs iedeva cenu, atjaunojam datubāzi
        set_price(name, float(price))
    else:
        saved = get_price(name)
        if saved is not None:
            saved = float(saved)
            print(f"Atrasta cena: {saved:.2f} EUR/gab.")
            choice = ask_choice_am()
            if choice == "a":
                price = saved
            else:
                new_price = ask_price("Jaunā cena: > ")
                set_price(name, float(new_price))
                print(f"✓ Cena atjaunināta: {name} → {float(new_price):.2f} EUR")
                price = new_price
        else:
            print("Cena nav zināma.")
            new_price = ask_price("Ievadi cenu: > ")
            set_price(name, float(new_price))
            print(f"✓ Cena saglabāta: {name} ({float(new_price):.2f} EUR)")
            price = new_price

    items = load_list()
    item = {"name": name, "qty": int(qty), "price": float(price)}
    items.append(item)
    save_list(items)

    line_total = calc_line_total(item)
    print(f"✓ Pievienots: {name} × {qty} ({float(price):.2f} EUR/gab.) = {line_total:.2f} EUR")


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
        cmd_add(sys.argv[2:])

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