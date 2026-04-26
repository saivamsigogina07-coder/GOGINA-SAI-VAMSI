from models.item import Item
from storage.json_store import load_data, save_data
from utils.validators import validate_date, validate_not_empty, validate_contact
from analysis.analyzer import generate_report
from visual.charts import show_charts
items = []
def load_items():
    global items
    data = load_data()
    items = []
    for d in data:
        item = Item(**d)
        items.append(item)
def save_items():
    data = []
    for item in items:
        data.append(item.to_dict())
    save_data(data)
def add_item(status):
    try:
        name = input("Name: ")
        if not validate_not_empty(name):
            print("Name cannot be empty!")
            return
        desc = input("Description: ")
        loc = input("Location: ")
        date = input("Date (YYYY-MM-DD): ")
        if not validate_date(date):
            print("Invalid date format!")
            return
        contact = input("Contact: ")
        if not validate_contact(contact):
            print("Invalid contact number!")
            return
        print("\nSelect Category:")
        print("1. Documents")
        print("2. Electronics")
        print("3. Books")
        print("4. Accessories")
        print("5. Stationery")
        print("6. Keys")
        choice = input("Enter category number: ")
        categories = {
            "1": "documents",
            "2": "electronics",
            "3": "books",
            "4": "accessories",
            "5": "stationery",
            "6": "keys"
        }
        category = categories.get(choice, "others")
        item = Item(name, desc, loc, date, contact, category, status)
        items.append(item)
        save_items()
        print("Item saved successfully!")
    except Exception as e:
        print("Error occurred:", e)
def list_items():
    if not items:
        print("No data available.")
        return
    for item in items:
        item.display()
def show_report():
    data = [item.to_dict() for item in items]
    generate_report(data)
def show_visuals():
    data = [item.to_dict() for item in items]
    show_charts(data)
def main():
    load_items()
    while True:
        print("\n===== LIL-CAMP SYSTEM =====")
        print("1. Add Lost Item")
        print("2. Add Found Item")
        print("3. List Items")
        print("4. Show Analytics Report")
        print("5. Show Graphs")
        print("6. Exit")
        ch = input("Enter choice: ")
        if ch == "1":
            add_item("lost")
        elif ch == "2":
            add_item("found")
        elif ch == "3":
            list_items()
        elif ch == "4":
            show_report()
        elif ch == "5":
            show_visuals()
        elif ch == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")
main()