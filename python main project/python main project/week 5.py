items = []          # list of dictionaries
categories = set()  # set for unique categories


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

    item = {
        "name": name,
        "description": description,
        "location": location,
        "date": date,
        "contact": contact,
        "category": category,
        "status": "lost"
    }

    items.append(item)
    categories.add(category.lower())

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

    item = {
        "name": name,
        "description": description,
        "location": location,
        "date": date,
        "contact": contact,
        "category": category,
        "status": "found"
    }

    items.append(item)
    categories.add(category.lower())

    print("Found item added!")


# -----------------------------
# Search Item
# -----------------------------
def search_item():
    keyword = input("Enter keyword: ").lower()
    found = False

    for item in items:
        if (keyword in item["name"].lower() or
            keyword in item["description"].lower()):
            
            print("\nMatch Found:")
            for key, value in item.items():
                print(key.capitalize(), ":", value)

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
        print("\n------------------")
        for key, value in item.items():
            print(key.capitalize(), ":", value)


# -----------------------------
# Show Categories (SET)
# -----------------------------
def show_categories():
    print("\nCategories:")
    for c in categories:
        print("-", c)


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
        print("5. Show Categories")
        print("6. Exit")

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
            show_categories()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


# Run program
main()