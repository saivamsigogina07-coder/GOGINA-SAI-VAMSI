items = []   # list of objects
# -----------------------------
# Item Class
# -----------------------------
class Item:
    def __init__(self, name, description, location, date, contact, category, status):
        self.name = name
        self.description = description
        self.location = location
        self.date = date
        self.contact = contact
        self.category = category
        self.status = status
    def display(self):
        print("\n------------------")
        print("Name      :", self.name)
        print("Desc      :", self.description)
        print("Location  :", self.location)
        print("Date      :", self.date)
        print("Contact   :", self.contact)
        print("Category  :", self.category)
        print("Status    :", self.status)
    def to_dict(self):
        return {
            "name": self.name,
            "description": self.description,
            "location": self.location,
            "date": self.date,
            "contact": self.contact,
            "category": self.category,
            "status": self.status
        }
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
    print("Lost item added!")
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
    print("Found item added!")
# -----------------------------
# Search Item
# -----------------------------
def search_item():
    keyword = input("Enter keyword: ").lower()
    found = False
    for item in items:
        if (keyword in item.name.lower() or keyword in item.description.lower()):
            item.display()
            found = True
    if not found:
        print("No item found.")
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
    while True:
        print("\n===== LOST ITEM LOGGER =====")
        print("1. Add Lost Item")
        print("2. Add Found Item")
        print("3. Search Item")
        print("4. List Items")
        print("5. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_lost_item()
        elif choice == "2":
            add_found_item()
        elif choice == "3":
            search_item()
        elif choice == "4":
            list_items()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")
# Run program
main()