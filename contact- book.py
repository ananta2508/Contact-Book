contacts = {}

# Add Contact
def add_contact():
    name = input("Enter Name: ").title()

    if name in contacts:
        print("Contact already exists!")
        return

    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    contacts[name] = {
        "Phone": phone,
        "Email": email
    }

    print("Contact added successfully!")

# View Contacts
def view_contacts():
    if not contacts:
        print("No contacts found.")
        return

    print("\n========== CONTACT LIST ==========")
    for name, details in contacts.items():
        print(f"\nName  : {name}")
        print(f"Phone : {details['Phone']}")
        print(f"Email : {details['Email']}")

# Search Contact
def search_contact():
    name = input("Enter contact name: ").title()

    if name in contacts:
        print("\nContact Found")
        print(f"Name  : {name}")
        print(f"Phone : {contacts[name]['Phone']}")
        print(f"Email : {contacts[name]['Email']}")
    else:
        print("Contact not found.")

# Update Contact
def update_contact():
    name = input("Enter contact name to update: ").title()

    if name in contacts:
        phone = input("Enter New Phone Number: ")
        email = input("Enter New Email: ")

        contacts[name]["Phone"] = phone
        contacts[name]["Email"] = email

        print("Contact updated successfully!")
    else:
        print("Contact not found.")

# Delete Contact
def delete_contact():
    name = input("Enter contact name to delete: ").title()

    if name in contacts:
        del contacts[name]
        print("Contact deleted successfully!")
    else:
        print("Contact not found.")

# Main Menu
while True:
    print("\n========== CONTACT BOOK ==========")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        add_contact()

    elif choice == "2":
        view_contacts()

    elif choice == "3":
        search_contact()

    elif choice == "4":
        update_contact()

    elif choice == "5":
        delete_contact()

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 6.")
