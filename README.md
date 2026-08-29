# Contact Book

This project is specially curated for Python learners aiming to practice the vital role of **CRUD** (Create, Read, Update, Delete) operations in data management. A database is a systematic collection of data, making the process of data management more streamlined. Databases facilitate the storage and manipulation of data, the retrieval of specific information, and ensuring data consistency, integrity, and security. These can include simple systems like your phone's contact list or more complex systems such as customer relationship management databases for multinational corporations.

This project implements a Contact Book application that allows users to execute CRUD operations on their contacts through a simple command-line interface. The Contact Book maintains contact details including name, phone number, and email.

## Understanding CRUD

**CRUD** is an acronym for **Create**, **Read**, **Update**, and **Delete**. These are the four basic operations that you can perform on any data. CRUD forms the backbone of most computer software and web applications, as these actions describe the essential functionality a system should have to manage data.

- **Create**: Adding new contacts to the contact book.
- **Read**: Viewing existing contacts. Data remains unchanged.
- **Update**: Modifying an existing contact's phone number or email.
- **Delete**: Removing an existing contact from the contact book.

This project is designed to help you grasp these concepts by implementing CRUD operations on a contacts collection.

## Project Structure

The structure of the project includes:

```
.
├── README.md
├── requirements.txt
└── src
    └── contact_book.py
```

- `README.md`: This file.
- `requirements.txt`: Python requirements file.
- `src/contact_book.py`: Main Python script implementing the `ContactBook` class (CRUD operations) along with the command-line menu.

## Requirements

- Python 3.x

No external packages are required for this project, but if you add any in the future, install them with:

```bash
pip install -r requirements.txt
```

## Usage

Run the application with:

```bash
python src/contact_book.py
```

You'll be presented with a menu to add, edit, view, or delete contacts, or quit the program.

## Hints

- Use a dictionary to store contacts, with the contact's name as the key for fast lookup.
- Handle the case where a contact already exists before adding a new one.
- Handle the case where a contact doesn't exist before updating or deleting it.
- Keep the core logic (the `ContactBook` class) separate from the CLI code that interacts with the user.

## Learning Outcomes

This project works as a practical guide to:

- Understand and implement CRUD operations.
- Learn to manage a contacts collection using Python.
- Practice writing clean, well-documented, object-oriented code.
- Build a simple, interactive command-line application.

## Conclusion

Apart from honing your Python coding skills, this project aims at providing a thorough understanding of CRUD operations and their implementation in the form of a simple Contact Book application.

## Learning Notes

This project was developed while following the **Project-Based Python** course by Pytopia.

The goal of this project is to practice:
- Python fundamentals
- Clean code organization
- Writing docstrings and documentation
- Git & GitHub workflow

I plan to continue improving this project by refactoring the code and adding new features (such as saving contacts to a file) as I progress.

## Acknowledgments

This project is based on the **Project-Based Python** course by Pytopia.

Original course repository:
https://github.com/pytopia/Project-Based-Python
