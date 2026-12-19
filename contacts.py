# import json
# from pathlib import Path

# DB = Path("contacts.json")

# def load_contacts():
#     return json.loads(DB.read_text(encoding="utf-8")) if DB.exists() else {}

# def save_contacts(data):
#     DB.write_text(json.dumps(data, indent=2), encoding="utf-8")

# data = load_contacts()
# cmd = input("add / search / delete: ").strip().lower()
# name = input("Name: ").strip()

# if cmd == "add":
#     data[name] = input("Phone: ").strip()
#     save_contacts(data)
#     print("Saved.")
# elif cmd == "search":
#     print(data.get(name, "Not found."))
# elif cmd == "delete":
#     data.pop(name, None)
#     save_contacts(data)
#     print("Deleted.")