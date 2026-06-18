def is_valid_phone(number):
    # must start with a plus sign
    if not number.startswith('+'):
        return False

    # allow only digits and hyphens after the plus
    for char in number[1:]:
        if not (char.isdigit() or char == '-'):
            return False

    # count numeric digits and enforce a maximum of 12
    digits = sum(1 for c in number if c.isdigit())
    if digits > 12:
        return False

    return True


def is_valid_email(email):
    return '@' in email and '.' in email


def display_results(results):
    for contact in results:
        print('-------------------------')
        print(f"Name:  {contact['name']}")
        print(f"Phone: {contact['number']}")
        print(f"Email: {contact['email']}")
    print('-------------------------')


def main():
    contacts = []

    def show_menu():
        print('\n=====Contacts manager====')
        print('1. Add Contact')
        print('2. View Contact')
        print('3. Update Contact')
        print('4. Delete Contact')
        print('5. Search Contacts')
        print('6. List All Contacts')
        print('7. Exit')

    while True:
        show_menu()
        choice = input('Choose an option (1 to 7): ').strip()

        if choice == '1':
            name = input('Enter the name: ').strip()
            number = input('Enter a number: ').strip()
            email = input('Enter email: ').strip()

            phone_ok = is_valid_phone(number)
            email_ok = is_valid_email(email)

            if not phone_ok or not email_ok:
                if not phone_ok:
                    print('Error: Phone must start with "+" and contain at most 12 digits (digits and hyphens allowed).')
                if not email_ok:
                    print('Error: Email must contain "@" and "."')
            else:
                contact = {'name': name, 'number': number, 'email': email}
                contacts.append(contact)
                print('Contact has been added.')

        elif choice == '2':
            if len(contacts) < 1:
                print('No contacts available.')
            else:
                name = input('Enter the name to view: ').strip()
                found = False
                for contact in contacts:
                    if contact['name'].lower() == name.lower():
                        display_results([contact])
                        found = True
                        break
                if not found:
                    print('No contact found with that name.')

        elif choice == '3':
            if len(contacts) < 1:
                print('No contacts to update.')
            else:
                name = input('Enter the name of the contact to update: ').strip()
                found = False
                for contact in contacts:
                    if contact['name'].lower() == name.lower():
                        found = True
                        print(f"\nFound: {contact['name']} | {contact['number']} | {contact['email']}")
                        print('What would you like to update?')
                        print('1. Name')
                        print('2. Phone')
                        print('3. Email')
                        field_choice = input('Choose (1-3): ').strip()

                        if field_choice == '1':
                            contact['name'] = input('Enter new name: ').strip()
                            print('Name updated successfully.')
                        elif field_choice == '2':
                            new_number = input('Enter new phone number: ').strip()
                            if is_valid_phone(new_number):
                                contact['number'] = new_number
                                print('Phone updated successfully.')
                            else:
                                print('Error: Phone number can only contain digits and hyphens.')
                        elif field_choice == '3':
                            new_email = input('Enter new email: ').strip()
                            if is_valid_email(new_email):
                                contact['email'] = new_email
                                print('Email updated successfully.')
                            else:
                                print('Error: Email must contain "@" and "."')
                        else:
                            print('Invalid choice.')
                        break
                if not found:
                    print('No contact found with that name.')

        elif choice == '4':
            if len(contacts) < 1:
                print('There are no contacts to show')
            else:
                name = input('Enter name to delete: ').strip()
                found = False
                for contact in contacts:
                    if contact['name'].lower() == name.lower():
                        choice_d = input('Do you want to delete this contact? [y/n]: ').strip().lower()
                        if choice_d == 'y':
                            contacts.remove(contact)
                            print('Contact has been deleted!')
                        found = True
                        break
                if not found:
                    print('No contact found with that name.')

        elif choice == '5':
            if len(contacts) < 1:
                print('No contacts are available')
            else:
                search_term = input('Enter name, phone, or email to search: ').lower().strip()
                results = []
                for contact in contacts:
                    if (search_term in contact['name'].lower()
                            or search_term in contact['number'].lower()
                            or search_term in contact['email'].lower()):
                        results.append(contact)

                if results:
                    display_results(results)
                else:
                    print('No matching contacts found.')

        elif choice == '6':
            if len(contacts) < 1:
                print('There are no contacts to show')
            else:
                display_results(contacts)

        elif choice == '7':
            print('Goodbye!')
            break

        else:
            print('Invalid choice, please enter 1-7.')


if __name__ == '__main__':
    main()
