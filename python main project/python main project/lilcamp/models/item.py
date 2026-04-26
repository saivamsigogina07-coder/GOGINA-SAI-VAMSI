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
        return self.__dict__