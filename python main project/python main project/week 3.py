items = []   # list to store items


while True:
    print("\n===== LOST ITEM LOGGER =====")
    print("1. Add Lost Item")
    print("2. Add Found Item")
    print("3. Search Item")
    print("4. List All Items")
    print("5. Exit")

    choice = input("Enter your choice: ")
    if choice == "1":
        name = input("Item Name: ")
        description = input("Description: ")
        location = input("Location: ")
        date = input("Date: ")
        contact = input("Contact: ")
        item = [name, description, location, date, contact, "lost"]
        items.append(item)
        print("Lost item added!")
    elif choice == "2":
        name = input("Item Name: ")
        description = input("Description: ")
        location = input("Location: ")
        date = input("Date: ")
        contact = input("Contact: ")
        item = [name, description, location, date, contact, "found"]
        items.append(item)

        print("Found item added!")
    elif choice == "3":
        keyword = input("Enter item name to search: ").lower()
        found = False
        for item in items:
            if keyword in item[0].lower():   # item[0] = name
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
    elif choice == "4":
        if not items:
            print("No items available.")
        else:
            for item in items:
                print("\n------------------")
                print("Name      :", item[0])
                print("Desc      :", item[1])
                print("Location  :", item[2])
                print("Date      :", item[3])
                print("Contact   :", item[4])
                print("Status    :", item[5])
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")