contacts = {
    "Ali": "09121234567",
    "Reza": "09351234567",
    "Sara": "09151234567"
}


while True:
    choice = input('''
1. Add contact
2. Search contact
3. Delete contact
4. Show contacts
5. Exit

Enter your choice: ''')

    choice=int(choice)

    if choice==1:
        new_contact_name=input(f'Enter your contact name: ')
        new_contact_number=input(f'Enter your contact number: ')
        contacts.update({new_contact_name: new_contact_number})

    if choice == 2:
        search_name = input(f'Enter contact name: ')
        if search_name in contacts:
            print(contacts[search_name])
        else:
            print('Contact not found')

    if choice == 3:
        contact_name = input(f'Enter contact name: ')
        if contact_name in contacts:
            del contacts[contact_name]
        else:
            print('Contact not found')

    if choice == 4:
        print(contacts)
    if choice == 5:
        break