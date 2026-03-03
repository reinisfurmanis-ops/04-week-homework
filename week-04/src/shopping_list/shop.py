import sys  # Komandrindas argumentu nolasīšanai (sys.argv)
from storage import load_list, save_list, get_price, set_price  # Darbs ar JSON failiem
from utils import calc_line_total, calc_grand_total, count_units  # Aprēķinu palīgfunkcijas


def print_usage():
    print("Lietošana:")
    print("  python shop.py add <Nosaukums> <Daudzums> [CenaParVienību]")  # Cena nav obligāta (3. solis)
    print("  python shop.py list")
    print("  python shop.py total")
    print("  python shop.py clear")


def parse_positive_int(value: str):
    try:
        n = int(value)  # Mēģina pārvērst tekstu par veselu skaitli
    except ValueError:
        return None  # Ja nevar pārvērst, atgriež None
    return n if n > 0 else None  # Atgriež tikai pozitīvu skaitli


def parse_positive_float(value: str):
    try:
        x = float(value)  # Mēģina pārvērst tekstu par decimālskaitli
    except ValueError:
        return None
    return x if x > 0 else None  # Atļauj tikai pozitīvu cenu


def ask_choice_am() -> str:
    """Atgriež 'a' vai 'm' (case-insensitive)."""
    while True:  # Cikls turpinās līdz ievade ir pareiza
        choice = input("[A]kceptēt / [M]ainīt? > ").strip().lower()  # Noņem atstarpes un padara mazajiem burtiem
        if choice in ("a", "m"):  # Pieņem gan a, gan m
            return choice
        print("Kļūda: ievadi A vai M.")


def ask_price(prompt: str) -> float:
    while True:
        s = input(prompt).strip()
        price = parse_positive_float(s)  # Validē ievadi
        if price is None:
            print("Kļūda: cenai jābūt pozitīvam skaitlim, piem., 1.80")
            continue
        return price  # Atgriež korektu cenu


def cmd_add(args: list[str]):  # add <name> <qty> [price]
    if len(args) < 2:  # Nepietiek argumentu
        print("Kļūda: add vajag vismaz <Nosaukums> <Daudzums>")
        print_usage()
        return

    name = args[0]
    qty = parse_positive_int(args[1])  # Validē daudzumu
    if qty is None:
        print("Kļūda: daudzumam jābūt pozitīvam veselam skaitlim, piem., 3")
        return

    price = None

    # Ja cena ir padota kā 3. arguments
    if len(args) >= 3:
        price = parse_positive_float(args[2])  # Validē cenu
        if price is None:
            print("Kļūda: cenai jābūt pozitīvam skaitlim, piem., 1.20")
            return
        set_price(name, float(price))  # Atjauno cenu datubāzē
    else:
        saved = get_price(name)  # Meklē cenu prices.json
        if saved is not None:
            saved = float(saved)
            print(f"Atrasta cena: {saved:.2f} EUR/gab.")
            choice = ask_choice_am()  # Lietotājs izvēlas A vai M
            if choice == "a":
                price = saved  # Pieņem veco cenu
            else:
                new_price = ask_price("Jaunā cena: > ")
                set_price(name, float(new_price))  # Atjauno datubāzi
                print(f"✓ Cena atjaunināta: {name} → {float(new_price):.2f} EUR")
                price = new_price
        else:
            print("Cena nav zināma.")
            new_price = ask_price("Ievadi cenu: > ")
            set_price(name, float(new_price))  # Saglabā jaunu cenu datubāzē
            print(f"✓ Cena saglabāta: {name} ({float(new_price):.2f} EUR)")
            price = new_price

    items = load_list()  # Nolasa iepirkumu sarakstu
    item = {"name": name, "qty": int(qty), "price": float(price)}  # Izveido produkta vārdnīcu
    items.append(item)  # Pievieno sarakstam
    save_list(items)  # Saglabā shopping.json

    line_total = calc_line_total(item)  # Aprēķina qty × price
    print(f"✓ Pievienots: {name} × {qty} ({float(price):.2f} EUR/gab.) = {line_total:.2f} EUR")


def cmd_list():
    items = load_list()
    print("Iepirkumu saraksts:")
    if not items:
        print("(tukšs)")
        return

    for i, item in enumerate(items, start=1):
        name = item.get("name", "")  # Droša piekļuve vārdnīcai
        qty = int(item.get("qty", 0))
        price = float(item.get("price", 0))
        line_total = calc_line_total(item)  # Aprēķina rindas summu
        print(f"{i}. {name} × {qty} — {price:.2f} EUR/gab. — {line_total:.2f} EUR")


def cmd_total():
    items = load_list()
    grand = calc_grand_total(items)  # Saskaita visas rindas summas
    units = count_units(items)  # Saskaita kopējo vienību skaitu
    print(f"Kopā: {grand:.2f} EUR ({units} vienības, {len(items)} produkti)")


def cmd_clear():
    save_list([])  # Aizvieto sarakstu ar tukšu
    print("✓ Saraksts notīrīts.")


def main():
    if len(sys.argv) < 2:
        print_usage()
        return

    cmd = sys.argv[1].lower()  # Case-insensitive komanda

    if cmd == "add":
        cmd_add(sys.argv[2:])  # Padod tikai argumentus bez komandas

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
    main()  # Programmas ieejas punkts