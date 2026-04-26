while True:
    print("\n===== LOST ITEM LOGGER =====")
    print("1. Add Lost Item")
    print("2. Add Found Item")
    print("3. Search Item")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        print("\nEnter Lost Item Details")
        name = input("Item Name: ")
        description = input("Description: ")
        location = input("Location: ")
        date = input("Date: ")
        contact = input("Contact: ")
        print("\nLost Item Recorded Successfully!")
    elif choice == "2":
        print("\nEnter Found Item Details")
        name = input("Item Name: ")
        description = input("Description: ")
        location = input("Location: ")
        date = input("Date: ")
        contact = input("Contact: ")
        print("\nFound Item Recorded Successfully!")
    elif choice == "3":
        search = input("Enter item name to search: ")
        print("Searching for:", search)
        print("Feature will be improved in next week")
    elif choice == "4":
        print("Exiting program...")
        break
    else:
        print("Invalid choice! Try again.")