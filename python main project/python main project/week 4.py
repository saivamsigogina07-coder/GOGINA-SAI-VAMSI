items = []


# -----------------------------
# Add Lost Item
# -----------------------------
def add_lost_item():
    name = input("Item Name: ")
    description = input("Description: ")
    location = input("Location: ")
    date = input("Date: ")
    contact = input("Contact: ")

    item = [name, description, location, date, contact, "lost"]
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

    item = [name, description, location, date, contact, "found"]
    items.append(item)

    print("Found item added!")


# -----------------------------
# Search Item
# -----------------------------
def search_item():
    keyword = input("Enter item name to search: ").lower()
    found = False

    for item in items:
        if keyword in item[0].lower():
            print("\nMatch Found:")
            print("Name      :", item[0])
            print("Desc      :", item[1])
            print("Location  :", item[2])
            print("Date      :", item[3])
            print("Contact   :", item[4])
            print("Status    :", item[5])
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
        print("Name      :", item[0])
        print("Desc      :", item[1])
        print("Location  :", item[2])
        print("Date      :", item[3])
        print("Contact   :", item[4])
        print("Status    :", item[5])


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
main()