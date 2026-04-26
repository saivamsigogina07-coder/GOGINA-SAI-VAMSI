items = []
# -----------------------------
# Base Class (Parent)
# -----------------------------
class BaseRecord:
    def __init__(self, name, description, location, date):
        self._name = name              # protected
        self._description = description
        self._location = location
        self._date = date
# -----------------------------
# Child Class (Item)
# -----------------------------
class Item(BaseRecord):
    def __init__(self, name, description, location, date, contact, category, status):
        # calling parent constructor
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
# List Items
# -----------------------------
def list_items():
    if not items:
        print("No items available.")
        return
    for item in items:
        item.display()
# -----------------------------
# Search Item
# -----------------------------
def search_item():
    keyword = input("Enter keyword: ").lower()
    found = False
    for item in items:
        if (keyword in item._name.lower() or
            keyword in item._description.lower()):
            item.display()
            found = True
    if not found:
        print("No item found.")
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