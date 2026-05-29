# Contact Management System

A command-line Contact Management System built using Python functions and dictionaries.
This project allows users to add, search, update, delete, and manage contacts with proper validation, file handling, and data persistence.

---

# Features

* Add new contacts
* Search contacts using partial matching
* Search contacts by phone number
* Update existing contacts
* Delete contacts with confirmation
* View all contacts in formatted layout
* Automatic JSON file saving/loading
* Export contacts to CSV
* Contact statistics
* Phone number validation
* Email validation
* Error handling and input validation

---

# Technologies Used

* Python
* Dictionaries
* Functions
* JSON
* CSV
* Regular Expressions (`re`)
* File Handling

---

# Project Structure

```bash
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── test_contacts.py
│── README.md
│── requirements.txt
└── .gitignore
```

---

# How to Run

## Run the main program

```bash
python contacts_manager.py
```

## Run the test file

```bash
python test_contacts.py
```

---

# Data Structure

```python
contacts = {
    "John Doe": {
        "phone": "1234567890",
        "email": "john@example.com",
        "address": "123 Main Street",
        "group": "Friends",
        "created_at": "2026-05-29T10:00:00",
        "updated_at": "2026-05-29T10:00:00"
    }
}
```

---

# What I Learned

* Creating reusable functions
* Working with nested dictionaries
* Input validation using regular expressions
* File handling with JSON and CSV
* Error handling using try-except
* Using string methods for formatting and cleaning data
* Building menu-driven Python applications

---

# Challenges Faced

## 1. Phone Number Validation

Handling different phone number formats was difficult.

### Solution

Used `re.sub()` to remove non-digit characters and validated the digit length.

---

## 2. Partial Search Functionality

Needed search functionality without exact name matching.

### Solution

Used `.lower()` with dictionary comprehension for case-insensitive matching.

---

## 3. Data Persistence

Contacts needed to remain saved after closing the program.

### Solution

Implemented JSON save/load functionality using the `json` module.

---

# Sample Output

```bash
==================================================
      CONTACT MANAGEMENT SYSTEM
==================================================

1. Add New Contact
2. Search Contact
3. Search by Phone
4. Update Contact
5. Delete Contact
6. View All Contacts
7. Export to CSV
8. View Statistics
9. Exit
```

---

# Validation Features

* Phone numbers must contain 10–15 digits
* Invalid emails are rejected
* Empty names are not allowed
* Duplicate contacts are detected
* Invalid menu choices are handled properly

---

# Modules Used

| Module   | Purpose                           |
| -------- | --------------------------------- |
| json     | Save and load contact data        |
| csv      | Export contacts to CSV            |
| re       | Validate phone numbers and emails |
| datetime | Store timestamps                  |

---

# Screenshots

## Main Menu

<img width="307" height="319" alt="mainmenu" src="https://github.com/user-attachments/assets/aeaec6c8-6481-439c-a7a8-0a8ecb19f930" />


---

## Adding a Contact


<img width="533" height="232" alt="contact" src="https://github.com/user-attachments/assets/71c6f58a-99e6-4cf9-b0e1-6972f04871ed" />

---

## Search Results

<img width="461" height="232" alt="search" src="https://github.com/user-attachments/assets/3f3e291d-db89-4201-82fa-1fd44ae2ba21" />

---

## Statistics

<img width="316" height="221" alt="statistics" src="https://github.com/user-attachments/assets/c322e084-5b37-4492-8f8c-407397d69f65" />


---

# Future Improvements

* GUI version using Tkinter or PyQt
* Database integration
* Password protection
* Contact favorites feature
* Contact profile pictures

---

# Conclusion

This project helped me improve my understanding of Python functions, dictionaries, validation, and file handling while building a complete CRUD-based application. It also improved my problem-solving and debugging skills through practical implementation.

#AUTHOR


Kangana Batghare
