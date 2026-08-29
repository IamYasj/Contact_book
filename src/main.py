"""A simple Caontact book application.
This module provides a contactbook class for adding, viewing, updaing,
and deleting contacts.
"""

from collections import defaultdict


class ContactBook:
    def __init__(self):
        self.contacts = defaultdict(dict)

    def add_contact(self, name: str, phone: str, email: str =None):
        """This method adds a new contact to the book.

        :param name: the contact's name, the unique key
        :type name: str
        :param phone: the contact's phone number
        :type phone: str
        :param email: the contact's email address, defaults to None
        :type email: str, optional
        """
        if name in self.contacts:
            print('Contact already exists!')
            return
        
        self.contacts[name]['phone'] = phone
        self.contacts[name]['email'] = email

    def view_contact(self):
        """This methods shows all the contacts that exist in contact book
        """
        for name, info in self.contacts.items():
            print(f'Name: {name}')
            print(f'Phone: {info.get("phone", "N/A")}')
            print(f'Email: {info.get("email", "N/A")}')
            print('-' * 50)

    def delete_contact(self, name: str):
        """the method delete a contact by name.

        :param name: the name of that contact to delete
        :type name: str
        """
        if name in self.contacts:
            del self.contacts[name]
            print('Contact deleted successfully!')
        else:
            print('Contact not found!')

    def update_contact(self, name: str, phone: str=None, email: str=None):
        """this method updates the info of an existing contact.

        :param name: the name of the contact you want to be updated
        :type name: str
        :param phone: new phone number, defaults to None
        :type phone: str, optional
        :param email: new email address, defaults to None
        :type email: str, optional
        """
        if name in self.contacts:
            if phone:
                self.contacts[name]['phone'] = phone
            if email:
                self.contacts[name]['email'] = email
            print('Contact updated successfully!')
            return
        
        print('Contact not found!')

if __name__ == "__main__":
    book = ContactBook()

    while True:
        print('\n\nWelcome to Contact book project!')
        print('1. Add contact')
        print('2. Edit contact')
        print('3. View contact')
        print('4. Delete contact')
        print('5. Quit')

        user_choice = input('please choose an option:')

        if user_choice == '5':
            break
        elif user_choice == '1':
            name = input('\nEnter contact name: ')
            phone = input('Enter contact phone: ')
            email = input('Enter contact emial: ')

            book.add_contact(name, phone, email)

        elif user_choice == '2':
            name = input('\nEnter contact name: ')
            phone = input('Enter contact phone: ')
            email = input('Enter contact emial: ')

            book.update_contact(name, phone, email)

        elif user_choice == '3':
            print('\n\nList of contacts: ')
            book.view_contact()

        elif user_choice == '4':
            name = input("\nEnter contact name: ")
            book.delete_contact(name)
