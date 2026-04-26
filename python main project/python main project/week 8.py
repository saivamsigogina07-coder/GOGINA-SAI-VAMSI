import json
FILE_NAME = "data.json"
items = []
# -----------------------------
# Base Class
# -----------------------------
class BaseRecord:
    def __init__(self, name, description, location, date):
        self._name = name
        self._description = description
        self._location = location
        self._date = date

# -----------------------------
# Item Class
# -----------------------------
class Item(BaseRecord):
    def __init__(self, name, description, location, date, contact, category, status):
        super().__init__(name, description, location, date)
        self.contact = contact
        self.category = category
        self.status = status
    def display(self):
        print("\n------------------")
        print("Name      :", self._name)
        print("Desc      :", self._description)
        print("Location  :", self._location)
        print("Date      :", self._date)
        print("Contact   :", self.contact)
        print("Category  :", self.category)
        print("Status    :", self.status)
    def to_dict(self):
        return {
            "name": self._name,
            "description": self._description,
            "location": self._location,
            "date": self._date,
            "contact": self.contact,
            "category": self.category,
            "status": self.status
        }
# -----------------------------
# Load Data (NO OS)
# -----------------------------
def load_data():
    global items
    try:
        with open(FILE_NAME, "r") as f:
            data = json.load(f)
            items = []
            for d in data:
                item = Item(
                    d["name"],
                    d["description"],
                    d["location"],
                    d["date"],
                    d["contact"],
                    d["category"],
                    d["status"]
                )
                items.append(item)
    except FileNotFoundError:
        items = []
    except json.JSONDecodeError:
        print("File is corrupted!")
        items = []
# -----------------------------
# Save Data
# -----------------------------
def save_data():
    data = []
    for item in items:
        data.append(item.to_dict())
    with open(FILE_NAME, "w") as f:
        json.dump(data, f, indent=4)
# -----------------------------
# Add Lost Item
# -----------------------------
def add_lost_item():
    name = input("Item Name: ")
    description = input("Description: ")
    location = input("Location: ")
    date = input("Date: ")
    contact = input("Contact: ")
    category = input("Category: ")
    item = Item(name, description, location, date, contact, category, "lost")
    items.append(item)
    save_data()
    print("Lost item saved!")
# -----------------------------
# Add Found Item
# -----------------------------
def add_found_item():
    name = input("Item Name: ")
    description = input("Description: ")
    location = input("Location: ")
    date = input("Date: ")
    contact = input("Contact: ")
    category = input("Category: ")
    item = Item(name, description, location, date, contact, category, "found")
    items.append(item)
    save_data()
    print("Found item saved!")
# -----------------------------
# List Items
# -----------------------------
def list_items():
    if not items:
        print("No items available.")
        return
    for item in items:
        item.display()

# -----------------------------
# Main Menu
# -----------------------------
def main():
    load_data()   # load data when program starts
    while True:
        print("\n===== LOST ITEM LOGGER =====")
        print("1. Add Lost Item")
        print("2. Add Found Item")
        print("3. List Items")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_lost_item()
        elif choice == "2":
            add_found_item()
        elif choice == "3":
            list_items()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")
# Run program
main()