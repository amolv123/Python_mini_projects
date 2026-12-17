# Contact Book (saves contacts in contacts.json)
import json
from pathlib import Path

FILE = Path("contacts.json")

def load_contacts():
    if FILE.exists():
        try:
            return json.loads(FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print("Contacts file is damaged; starting with an empty list.")
    return []

def save_contacts(contacts):
    FILE.write_text(json.dumps(contacts, indent=4), encoding="utf-8")

contacts = load_contacts()

while True:
    print("\\n1. Add contact  2. View contacts  3. Search  4. Delete  5. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        name = input("Name: ").strip()
        phone = input("Phone: ").strip()
        if name and phone:
            contacts.append({"name": name, "phone": phone})
            save_contacts(contacts)
            print("Contact saved.")
        else:
            print("Name and phone are required.")
    elif choice == "2":
        if not contacts:
            print("No contacts saved.")
        for contact in contacts:
            print(contact["name"], "-", contact["phone"])
    elif choice == "3":
        term = input("Search name: ").strip().lower()
        matches = [c for c in contacts if term in c["name"].lower()]
        for contact in matches:
            print(contact["name"], "-", contact["phone"])
        if not matches:
            print("No matching contact.")
    elif choice == "4":
        term = input("Enter exact name to delete: ").strip().lower()
        before = len(contacts)
        contacts = [c for c in contacts if c["name"].lower() != term]
        if len(contacts) < before:
            save_contacts(contacts)
            print("Contact deleted.")
        else:
            print("Contact not found.")
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
