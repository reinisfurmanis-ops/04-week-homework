import json
import sys
import os

CONTACTS_FILE = 'contacts.json'

def load_contacts():
    if not os.path.exists(CONTACTS_FILE):
        return []
    with open(CONTACTS_FILE, 'r') as f:
        return json.load(f)
    
def save_contacts(contacts):
    with open(CONTACTS_FILE, 'w') as f:
        json.dump(contacts, f, indent=2, ensure_ascii=False)
                  
def add_contacts(name: str, phone: str) -> None:
    contacts = load_contacts()
    contacts.append({"name": name, "phone": phone})
    save_contacts(contacts)
    print (f"Piecienots: {name} ({phone})")

def list_contacts() -> None:
    contacts = load_contacts()
    print("Kontakti:")
    if not contacts:
        print("Nav neviena kontakta.")
        return
    for i, c in enumerate(contacts, start=1):
        print(f"{i}. {c.get('name', '')} — {c.get('phone', '')}")

def search_contacts(query: str) -> None:
    contacts = load_contacts()
    q = query.lower()

    found = []
    for c in contacts:
        name = c.get("name", "")
        if q in name.lower():
            found.append(c)

    print(f"Atrasti {len(found)} kontakti:")
    if not found:
        return

    for i, c in enumerate(found, start=1):
        print(f"{i}. {c.get('name', '')} — {c.get('phone', '')}")


def print_usage() -> None:
    print("Lietošana:")
    print('  python contacts.py add "Vārds Uzvārds" "+371 26123456"')
    print("  python contacts.py list")
    print("  python contacts.py search <vārda_daļa>")


def main() -> None:
    if len(sys.argv) < 2:
        print_usage()
        return

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 4:
            print("Kļūda: add komandai vajag vārdu un telefonu.")
            print_usage()
            return
        name = sys.argv[2]
        phone = sys.argv[3]
        add_contact(name, phone)

    elif command == "list":
        list_contacts()

    elif command == "search":
        if len(sys.argv) < 3:
            print("Kļūda: search komandai vajag meklējamo tekstu.")
            print_usage()
            return
        query = sys.argv[2]
        search_contacts(query)

    else:
        print(f"Kļūda: nezināma komanda '{command}'.")
        print_usage()


if __name__ == "__main__":
    main()