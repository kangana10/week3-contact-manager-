# Contact Management System
# Week 3 Project - Functions & Dictionaries

import json
import re
import csv
from datetime import datetime, timedelta

FILENAME = "contacts_data.json"

# ─────────────────────────────────────────────
# VALIDATION HELPERS
# ─────────────────────────────────────────────

def validate_phone(phone):
    """Validate phone number — accepts any format with 10-15 digits."""
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    """Validate email format using regex."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_name(name):
    """Name must be non-empty and contain only letters/spaces/hyphens."""
    return bool(name) and bool(re.match(r"^[A-Za-z\s\-']+$", name))

# ─────────────────────────────────────────────
# FILE OPERATIONS
# ─────────────────────────────────────────────

def load_from_file():
    """Load contacts from JSON file on startup."""
    try:
        with open(FILENAME, 'r') as f:
            contacts = json.load(f)
        print(f"✅ Loaded {len(contacts)} contact(s) from {FILENAME}")
        return contacts
    except FileNotFoundError:
        print("✅ No existing contacts file found. Starting fresh.")
        return {}
    except json.JSONDecodeError:
        print("⚠️  Contacts file is corrupted. Starting fresh.")
        return {}

def save_to_file(contacts):
    """Save contacts dictionary to JSON file."""
    try:
        with open(FILENAME, 'w') as f:
            json.dump(contacts, f, indent=2)
        print(f"✅ Contacts saved to {FILENAME}")
    except IOError as e:
        print(f"❌ Error saving contacts: {e}")

def export_to_csv(contacts):
    """Export all contacts to a CSV file."""
    if not contacts:
        print("No contacts to export.")
        return

    csv_file = "contacts_export.csv"
    fieldnames = ['name', 'phone', 'email', 'address', 'group', 'created_at', 'updated_at']

    try:
        with open(csv_file, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for name, info in contacts.items():
                row = {'name': name}
                row.update(info)
                writer.writerow(row)
        print(f"✅ Contacts exported to {csv_file}")
    except IOError as e:
        print(f"❌ Error exporting contacts: {e}")

# ─────────────────────────────────────────────
# CRUD FUNCTIONS
# ─────────────────────────────────────────────

def add_contact(contacts):
    """Add a new contact with validation."""
    print("\n--- ADD NEW CONTACT ---")

    # Get and validate name
    while True:
        name = input("Enter contact name: ").strip().title()
        if not validate_name(name):
            print("Name must only contain letters, spaces, or hyphens.")
            continue
        if name in contacts:
            print(f"Contact '{name}' already exists!")
            choice = input("Update instead? (y/n): ").strip().lower()
            if choice == 'y':
                update_contact(contacts, name)
            return contacts
        break

    # Get and validate phone
    while True:
        phone = input("Enter phone number: ").strip()
        is_valid, cleaned = validate_phone(phone)
        if is_valid:
            break
        print("Invalid phone number! Enter 10-15 digits (any format).")

    # Optional email
    while True:
        email = input("Enter email (optional, Enter to skip): ").strip().lower()
        if not email or validate_email(email):
            break
        print("Invalid email format! Try again.")

    address = input("Enter address (optional, Enter to skip): ").strip()
    group = input("Enter group (Friends / Work / Family / Other): ").strip().title() or "Other"

    contacts[name] = {
        'phone': cleaned,
        'email': email or None,
        'address': address or None,
        'group': group,
        'created_at': datetime.now().isoformat(),
        'updated_at': datetime.now().isoformat()
    }

    print(f"✅ Contact '{name}' added successfully!")
    save_to_file(contacts)
    return contacts

def search_contacts(contacts, search_term=None):
    """Search contacts by name (partial, case-insensitive match)."""
    if search_term is None:
        search_term = input("Enter name to search: ").strip()
    if not search_term:
        print("Search term cannot be empty.")
        return {}

    term = search_term.lower()
    results = {name: info for name, info in contacts.items()
               if term in name.lower()}
    display_search_results(results)
    return results

def search_by_phone(contacts):
    """Search contacts by phone number."""
    phone = input("Enter phone number to search: ").strip()
    digits = re.sub(r'\D', '', phone)
    results = {name: info for name, info in contacts.items()
               if digits in info['phone']}
    display_search_results(results)
    return results

def update_contact(contacts, name=None):
    """Update fields of an existing contact."""
    print("\n--- UPDATE CONTACT ---")

    if name is None:
        name = input("Enter the name of the contact to update: ").strip().title()

    if name not in contacts:
        print(f"Contact '{name}' not found.")
        return contacts

    info = contacts[name]
    print(f"\nEditing: {name}")
    print("Press Enter to keep the current value.\n")

    # Phone
    current_phone = info['phone']
    while True:
        new_phone = input(f"Phone [{current_phone}]: ").strip()
        if not new_phone:
            break
        is_valid, cleaned = validate_phone(new_phone)
        if is_valid:
            info['phone'] = cleaned
            break
        print("Invalid phone number. Try again.")

    # Email
    current_email = info.get('email') or ''
    while True:
        new_email = input(f"Email [{current_email}]: ").strip().lower()
        if not new_email:
            break
        if validate_email(new_email):
            info['email'] = new_email
            break
        print("Invalid email format. Try again.")

    # Address
    current_address = info.get('address') or ''
    new_address = input(f"Address [{current_address}]: ").strip()
    if new_address:
        info['address'] = new_address

    # Group
    current_group = info.get('group') or 'Other'
    new_group = input(f"Group [{current_group}]: ").strip().title()
    if new_group:
        info['group'] = new_group

    info['updated_at'] = datetime.now().isoformat()
    contacts[name] = info
    print(f"✅ Contact '{name}' updated successfully!")
    save_to_file(contacts)
    return contacts

def delete_contact(contacts):
    """Delete a contact with confirmation."""
    print("\n--- DELETE CONTACT ---")
    name = input("Enter the name of the contact to delete: ").strip().title()

    if name not in contacts:
        print(f"Contact '{name}' not found.")
        return contacts

    confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").strip().lower()
    if confirm == 'y':
        del contacts[name]
        print(f"✅ Contact '{name}' deleted.")
        save_to_file(contacts)
    else:
        print("Deletion cancelled.")
    return contacts

def display_all(contacts):
    """Display all contacts in a formatted view."""
    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    if not contacts:
        print("No contacts found.")
        return

    print("=" * 60)
    for name, info in sorted(contacts.items()):
        print(f"👤 {name}")
        print(f"   📞 {info['phone']}")
        if info.get('email'):
            print(f"   📧 {info['email']}")
        if info.get('address'):
            print(f"   📍 {info['address']}")
        print(f"   👥 {info['group']}")
        print("-" * 40)

# ─────────────────────────────────────────────
# DISPLAY HELPERS
# ─────────────────────────────────────────────

def display_search_results(results):
    """Print search results in formatted style."""
    if not results:
        print("No contacts found.")
        return
    print(f"\nFound {len(results)} contact(s):")
    print("-" * 50)
    for i, (name, info) in enumerate(results.items(), 1):
        print(f"{i}. {name}")
        print(f"   📞 Phone: {info['phone']}")
        if info.get('email'):
            print(f"   📧 Email: {info['email']}")
        if info.get('address'):
            print(f"   📍 Address: {info['address']}")
        print(f"   👥 Group: {info['group']}")
        print()

# ─────────────────────────────────────────────
# STATISTICS
# ─────────────────────────────────────────────

def show_statistics(contacts):
    """Show summary statistics about the contacts."""
    print("\n--- CONTACT STATISTICS ---")
    total = len(contacts)
    print(f"Total Contacts: {total}")

    if total == 0:
        return

    # Group breakdown
    groups = {}
    for info in contacts.values():
        g = info.get('group', 'Other')
        groups[g] = groups.get(g, 0) + 1

    print("\nContacts by Group:")
    for group, count in sorted(groups.items()):
        print(f"  {group}: {count} contact(s)")

    # Recently updated (last 7 days)
    cutoff = datetime.now() - timedelta(days=7)
    recent = sum(
        1 for info in contacts.values()
        if datetime.fromisoformat(info.get('updated_at', '1970-01-01')) >= cutoff
    )
    print(f"\nRecently Updated (last 7 days): {recent}")

# ─────────────────────────────────────────────
# MAIN MENU
# ─────────────────────────────────────────────

def show_menu():
    """Print the main menu."""
    print("\n" + "=" * 30)
    print("        MAIN MENU")
    print("=" * 30)
    print("1. Add New Contact")
    print("2. Search Contact")
    print("3. Search by Phone")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. View All Contacts")
    print("7. Export to CSV")
    print("8. View Statistics")
    print("9. Exit")
    print("=" * 30)

def main():
    print("=" * 50)
    print("      CONTACT MANAGEMENT SYSTEM")
    print("=" * 50)

    contacts = load_from_file()

    while True:
        show_menu()
        choice = input("Enter your choice (1-9): ").strip()

        if choice == '1':
            contacts = add_contact(contacts)
        elif choice == '2':
            search_contacts(contacts)
        elif choice == '3':
            search_by_phone(contacts)
        elif choice == '4':
            contacts = update_contact(contacts)
        elif choice == '5':
            contacts = delete_contact(contacts)
        elif choice == '6':
            display_all(contacts)
        elif choice == '7':
            export_to_csv(contacts)
        elif choice == '8':
            show_statistics(contacts)
        elif choice == '9':
            save_to_file(contacts)
            print("\n" + "=" * 50)
            print("Thank you for using Contact Management System!")
            print("=" * 50)
            break
        else:
            print("❌ Invalid choice. Please enter a number between 1 and 9.")


if __name__ == "__main__":
    main()
