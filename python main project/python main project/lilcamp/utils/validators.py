from datetime import datetime
def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
        return True
    except:
        return False
def validate_not_empty(value):
    return value.strip() != ""
def validate_contact(contact):
    return contact.isdigit() and len(contact) >= 10