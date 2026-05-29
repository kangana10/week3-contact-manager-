# test_contacts.py
# Unit tests for Contact Management System

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from contacts_manager import (
    validate_phone,
    validate_email,
    validate_name,
    search_contacts,
    show_statistics,
)

# ─────────────────────────────────────────────
# SAMPLE DATA
# ─────────────────────────────────────────────

SAMPLE_CONTACTS = {
    "John Doe": {
        "phone": "12345678900",
        "email": "john@example.com",
        "address": "123 Main Street",
        "group": "Friends",
        "created_at": "2025-01-01T10:00:00",
        "updated_at": "2025-01-01T10:00:00"
    },
    "Jane Smith": {
        "phone": "09876543210",
        "email": "jane@work.com",
        "address": None,
        "group": "Work",
        "created_at": "2025-01-02T09:00:00",
        "updated_at": "2025-01-02T09:00:00"
    },
    "Johnny Appleseed": {
        "phone": "11112223333",
        "email": None,
        "address": "789 Orchard Rd",
        "group": "Family",
        "created_at": "2025-01-03T08:00:00",
        "updated_at": "2025-01-03T08:00:00"
    }
}

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────

passed = 0
failed = 0

def check(description, result, expected=True):
    global passed, failed
    status = "✅ PASS" if result == expected else "❌ FAIL"
    if result != expected:
        failed += 1
        print(f"{status}  {description}  (got {result!r}, expected {expected!r})")
    else:
        passed += 1
        print(f"{status}  {description}")

# ─────────────────────────────────────────────
# TESTS
# ─────────────────────────────────────────────

print("\n=== PHONE VALIDATION TESTS ===")
check("Standard 10-digit number",          validate_phone("9876543210")[0])
check("US format with brackets",           validate_phone("+1 (234) 567-8900")[0])
check("International 15-digit number",     validate_phone("123456789012345")[0])
check("Too short (5 digits) → reject",     validate_phone("12345")[0],        False)
check("Empty string → reject",             validate_phone("")[0],             False)
check("Cleaned digits returned",           validate_phone("+1 (234) 567-8900")[1], "12345678900")

print("\n=== EMAIL VALIDATION TESTS ===")
check("Standard email valid",              validate_email("user@example.com"))
check("Subdomain email valid",             validate_email("user@mail.example.co.uk"))
check("Missing @ → reject",               validate_email("userexample.com"),  False)
check("Missing domain → reject",           validate_email("user@"),            False)
check("Missing TLD → reject",             validate_email("user@example"),     False)

print("\n=== NAME VALIDATION TESTS ===")
check("Normal name valid",                 validate_name("John Doe"))
check("Name with hyphen valid",            validate_name("Mary-Jane Watson"))
check("Empty string → reject",            validate_name(""),                  False)
check("Name with digits → reject",        validate_name("John2 Doe"),         False)

print("\n=== SEARCH TESTS ===")
results = search_contacts(SAMPLE_CONTACTS, "john")
check("Partial search 'john' finds 2",     len(results), 2)

results = search_contacts(SAMPLE_CONTACTS, "jane")
check("Search 'jane' finds 1",            len(results), 1)

results = search_contacts(SAMPLE_CONTACTS, "JOHN")
check("Case-insensitive search works",     len(results), 2)

results = search_contacts(SAMPLE_CONTACTS, "xyz_not_a_name")
check("No match returns empty dict",       len(results), 0)

print("\n=== STATISTICS TEST ===")
print("(Running show_statistics — visual check only)")
show_statistics(SAMPLE_CONTACTS)

print("\n=== SUMMARY ===")
total = passed + failed
print(f"Passed: {passed}/{total}")
print(f"Failed: {failed}/{total}")
if failed == 0:
    print("🎉 All tests passed!")
else:
    print("⚠️  Some tests failed — check output above.")
