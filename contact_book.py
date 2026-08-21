
def add_contact(contact_book):
    name = input("Enter the name you want to add: ")
    if name in contact_book:
        print("Contact already exists")
    phone = input("Enter the phone number you want to add: ")
    email = input("Enter the email you want to add: ")
    contact_book[name] = {
        "phone": phone,
        "email": email
    }
    print("Contact added successfully")
def search_contact(contact_book):
    name = input("Enter the name you want to search: ")
    if name in contact_book:
        print(contact_book[name])
    elif name not in contact_book:
        print("Contact does not exist")
def delete_contact(contact_book):
    name = input("Enter the name you want to delete: ")
    if name in contact_book:
        del contact_book[name]
        print("Contact deleted successfully")
    else:
        print("Contact does not exist")

def view_all(contact_book):
    print(contact_book)
if __name__ == "__main__":
    contact_book = {
        "shane": {"phone": "0607700900", "email": "smrm@gmail.com"},
    }
    print("""
    Pick from the following options:
    1. Add a new dictionary
    2. Search for contact details
    3. delete contact
    4. View all contacts
    5. Exit
    """)
    while True:
        option = int(input("Enter your choice: "))
        if option == 1:
            add_contact(contact_book)
        elif option == 2:
            search_contact(contact_book)
        elif option == 3:
            delete_contact(contact_book)
        elif option == 4:
            view_all(contact_book)
        elif option == 5:
            print("Thank you for using this program")
            break
        else:
            print("Please enter a valid option choose from 1 to 5")

