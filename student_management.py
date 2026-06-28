"""
Student Record Management System
=================================
A menu-driven Python application that stores student records in CSV and JSON files.
Demonstrates: file handling, error handling, custom exceptions, and logging.

"""

import csv
import json
import logging
import os
from datetime import datetime

# ─────────────────────────────────────────────
# FILE NAMES
# ─────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "student.csv")      # stores basic student info
JSON_FILE = os.path.join(BASE_DIR, "students.json")   # stores extra student details
LOG_FILE = os.path.join(BASE_DIR, "student_system.log")

# ─────────────────────────────────────────────
# LOGGING SETUP
# Logs every action and error to student_system.log
# ─────────────────────────────────────────────
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

def log(message, level="info"):
    """Write a message to the log file."""
    if level == "error":
        logging.error(message)
    elif level == "warning":
        logging.warning(message)
    else:
        logging.info(message)


# ─────────────────────────────────────────────
# CUSTOM EXCEPTIONS
# ─────────────────────────────────────────────
class StudentNotFoundError(Exception):
    """Raised when a student registration number does not exist."""
    pass

class DuplicateStudentError(Exception):
    """Raised when trying to add a student that already exists."""
    pass

class InvalidInputError(Exception):
    """Raised when the user enters invalid data (e.g. empty name)."""
    pass


# ─────────────────────────────────────────────
# CSV HELPERS  (basic info: reg_no, name, course, year)
# ─────────────────────────────────────────────
CSV_HEADERS = ["reg_no", "name", "course", "year"]


def read_csv():
    """Return all student rows from the CSV file as a list of dicts."""
    students = []

    # If the file doesn't exist yet, create it with just the header row.
    # This prevents DictReader from returning garbage on an empty file.
    if not os.path.exists(CSV_FILE):
        write_csv([])
        return students

    try:
        with open(CSV_FILE, newline="") as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Only keep rows that have a real reg_no value.
                # An empty or corrupt file can produce rows like {None: []}.
                if not isinstance(row, dict):
                    continue

                reg_no = (row.get("reg_no") or "").strip()
                if reg_no:
                    students.append({
                        "reg_no": reg_no,
                        "name": (row.get("name") or "").strip(),
                        "course": (row.get("course") or "").strip(),
                        "year": (row.get("year") or "").strip(),
                    })
    except Exception as e:
        log(f"Error reading CSV: {e}", "error")
    return students

def write_csv(students):
    """Overwrite the CSV file with the given list of student dicts."""
    try:
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=CSV_HEADERS)
            writer.writeheader()
            writer.writerows(students)
    except Exception as e:
        log(f"Error writing CSV: {e}", "error")
        raise  # re-raise so the caller knows something went wrong


# ─────────────────────────────────────────────
# JSON HELPERS  (extra info: address, contact, program)
# ─────────────────────────────────────────────
def read_json():
    """Return the JSON dict {reg_no: {details}} or {} if missing."""
    try:
        with open(JSON_FILE, encoding="utf-8") as f:
            data = json.load(f)
            if isinstance(data, dict):
                return data
            return {}
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError as e:
        log(f"Corrupt JSON file: {e}", "error")
        return {}

def write_json(data):
    """Save the dict to the JSON file, nicely formatted."""
    try:
        with open(JSON_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
            f.write("\n")
    except Exception as e:
        log(f"Error writing JSON: {e}", "error")
        raise


# ─────────────────────────────────────────────
# INPUT VALIDATION HELPERS
# ─────────────────────────────────────────────
def get_input(prompt, allow_empty=False):
    """
    Ask the user for input.
    Raises InvalidInputError if the answer is blank and allow_empty is False.
    """
    value = input(prompt).strip()
    if not allow_empty and not value:
        raise InvalidInputError("Input cannot be empty.")
    return value

def get_year():
    """Ask for a year of study (1-5) and validate it."""
    while True:
        try:
            year = int(get_input("Year of study (1-5): "))
            if year < 1 or year > 5:
                raise InvalidInputError("Year must be between 1 and 5.")
            return str(year)
        except ValueError:
            print("  ⚠  Please enter a number.")
        except InvalidInputError as e:
            print(f"  ⚠  {e}")


# ─────────────────────────────────────────────
# CORE FUNCTIONS
# ─────────────────────────────────────────────

def add_student():
    """
    Collect student details from the user and save them.
    - Basic info  → CSV
    - Extra info  → JSON
    Raises DuplicateStudentError if reg_no already exists.
    """
    print("\n── Add New Student ──────────────────────")
    try:
        reg_no  = get_input("Registration number (e.g. 24/U/1234): ").upper()
        name    = get_input("Full name: ").title()
        course  = get_input("Course (e.g. BSc Computer Science): ").title()
        year    = get_year()
        address = get_input("Address: ")
        contact = get_input("Contact (phone/email): ")
        program = get_input("Program type (Day / Evening / Distance): ").title()

        # Check for duplicate
        students = read_csv()
        for s in students:
            if s.get("reg_no") == reg_no:
                raise DuplicateStudentError(f"Student {reg_no} already exists.")

        # Save basic info to CSV
        students.append({"reg_no": reg_no, "name": name, "course": course, "year": year})
        write_csv(students)

        # Save extra info to JSON
        details = read_json()
        details[reg_no] = {"address": address, "contact": contact, "program": program}
        write_json(details)

        print(f"\n  ✓  Student {name} ({reg_no}) added successfully!")
        log(f"Added student: {reg_no} – {name}")

    except DuplicateStudentError as e:
        print(f"\n  ✗  {e}")
        log(str(e), "warning")
    except InvalidInputError as e:
        print(f"\n  ✗  Invalid input: {e}")
        log(f"Invalid input during add: {e}", "warning")
    except Exception as e:
        print(f"\n  ✗  Unexpected error: {e}")
        log(f"Unexpected error in add_student: {e}", "error")
    finally:
        # 'finally' always runs – good for cleanup or confirmation messages
        print("── End of Add ──────────────────────────")


def view_all_students():
    """Display all students from the CSV file in a simple table."""
    print("\n── All Students ─────────────────────────")
    try:
        students = read_csv()
        if not students:
            print("  No students found. Add some first!")
            log("Viewed all students – list is empty.")
            return

        # Print table header
        print(f"{'REG NO':<20} {'NAME':<25} {'COURSE':<30} {'YEAR'}")
        print("-" * 80)
        for s in students:
            print(f"{s.get('reg_no', ''):<20} {s.get('name', ''):<25} {s.get('course', ''):<30} {s.get('year', '')}")

        print(f"\n  Total students: {len(students)}")
        log(f"Viewed all students – {len(students)} record(s) shown.")

    except Exception as e:
        print(f"\n  ✗  Could not load students: {e}")
        log(f"Error in view_all_students: {e}", "error")
    finally:
        print("── End of List ─────────────────────────")


def search_student():
    """Search for a student by registration number and show all their details."""
    print("\n── Search Student ───────────────────────")
    try:
        reg_no = get_input("Enter registration number: ").upper()
        
        # Look in CSV
        students = read_csv()
        found = next((s for s in students if s.get("reg_no") == reg_no), None)
        if not found:
            raise StudentNotFoundError(f"No student found with reg no: {reg_no}")

        # Look in JSON for extra details
        details = read_json().get(reg_no, {})

        print(f"\n  Registration No : {found['reg_no']}")
        print(f"  Name            : {found['name']}")
        print(f"  Course          : {found['course']}")
        print(f"  Year            : {found['year']}")
        print(f"  Address         : {details.get('address', 'N/A')}")
        print(f"  Contact         : {details.get('contact', 'N/A')}")
        print(f"  Program         : {details.get('program', 'N/A')}")

        log(f"Searched for student: {reg_no} – found.")

    except StudentNotFoundError as e:
        print(f"\n  ✗  {e}")
        log(str(e), "warning")
    except InvalidInputError as e:
        print(f"\n  ✗  {e}")
        log(f"Invalid input in search: {e}", "warning")
    except Exception as e:
        print(f"\n  ✗  Unexpected error: {e}")
        log(f"Error in search_student: {e}", "error")
    finally:
        print("── End of Search ───────────────────────")


def update_student():
    """
    Let the user update a student's details.
    Press ENTER to keep the current value for any field.
    """
    print("\n── Update Student ───────────────────────")
    try:
        reg_no = get_input("Enter registration number to update: ").upper()

        students = read_csv()
        student_index = next((i for i, s in enumerate(students) if s.get("reg_no") == reg_no), None)
        if student_index is None:
            raise StudentNotFoundError(f"No student found with reg no: {reg_no}")

        s = students[student_index]
        details = read_json()
        d = details.get(reg_no, {})

        print("  (Press ENTER to keep the current value)\n")

        # Update each field – keep old value if user presses ENTER
        new_name    = get_input(f"  Name [{s['name']}]: ", allow_empty=True) or s["name"]
        new_course  = get_input(f"  Course [{s['course']}]: ", allow_empty=True) or s["course"]
        new_year_input = get_input(f"  Year [{s['year']}]: ", allow_empty=True)
        new_year    = new_year_input if new_year_input else s["year"]
        new_address = get_input(f"  Address [{d.get('address','N/A')}]: ", allow_empty=True) or d.get("address","")
        new_contact = get_input(f"  Contact [{d.get('contact','N/A')}]: ", allow_empty=True) or d.get("contact","")
        new_program = get_input(f"  Program [{d.get('program','N/A')}]: ", allow_empty=True) or d.get("program","")

        # Validate year if changed
        if new_year_input:
            try:
                if not (1 <= int(new_year) <= 5):
                    raise InvalidInputError("Year must be between 1 and 5.")
            except ValueError:
                raise InvalidInputError("Year must be a number.")

        # Save updated CSV row
        students[student_index] = {"reg_no": reg_no, "name": new_name.title(),
                                   "course": new_course.title(), "year": new_year}
        write_csv(students)

        # Save updated JSON entry
        details[reg_no] = {"address": new_address, "contact": new_contact,
                           "program": new_program.title()}
        write_json(details)

        print(f"\n  ✓  Student {reg_no} updated successfully!")
        log(f"Updated student: {reg_no}")

    except StudentNotFoundError as e:
        print(f"\n  ✗  {e}")
        log(str(e), "warning")
    except InvalidInputError as e:
        print(f"\n  ✗  {e}")
        log(f"Invalid input in update: {e}", "warning")
    except Exception as e:
        print(f"\n  ✗  Unexpected error: {e}")
        log(f"Error in update_student: {e}", "error")
    finally:
        print("── End of Update ───────────────────────")


def delete_student():
    """Remove a student from both the CSV and JSON files."""
    print("\n── Delete Student ───────────────────────")
    try:
        reg_no = get_input("Enter registration number to delete: ").upper()

        students = read_csv()
        new_students = [s for s in students if s.get("reg_no") != reg_no]

        if len(new_students) == len(students):
            raise StudentNotFoundError(f"No student found with reg no: {reg_no}")

        # Confirm before deleting
        confirm = get_input(f"  Are you sure you want to delete {reg_no}? (yes/no): ", allow_empty=True).lower()
        if confirm != "yes":
            print("  Deletion cancelled.")
            log(f"Deletion cancelled for: {reg_no}")
            return

        write_csv(new_students)

        # Remove from JSON too
        details = read_json()
        details.pop(reg_no, None)
        write_json(details)

        print(f"\n  ✓  Student {reg_no} deleted successfully!")
        log(f"Deleted student: {reg_no}")

    except StudentNotFoundError as e:
        print(f"\n  ✗  {e}")
        log(str(e), "warning")
    except InvalidInputError as e:
        print(f"\n  ✗  {e}")
        log(f"Invalid input in delete: {e}", "warning")
    except Exception as e:
        print(f"\n  ✗  Unexpected error: {e}")
        log(f"Error in delete_student: {e}", "error")
    finally:
        print("── End of Delete ───────────────────────")


# ─────────────────────────────────────────────
# MAIN MENU
# ─────────────────────────────────────────────
def show_menu():
    """Print the main menu options."""
    print("\n" + "=" * 45)
    print("   STUDENT RECORD MANAGEMENT SYSTEM")
    print("=" * 45)
    print("  1. Add a new student")
    print("  2. View all students")
    print("  3. Search for a student")
    print("  4. Update student details")
    print("  5. Delete a student")
    print("  6. Exit")
    print("=" * 45)

def main():
    """Entry point – runs the menu loop."""
    log("=" * 40)
    log("System started")

    print("\nWelcome to the Student Record Management System!")

    while True:
        show_menu()
        try:
            choice = get_input("Enter your choice (1-6): ")

            if choice == "1":
                add_student()
            elif choice == "2":
                view_all_students()
            elif choice == "3":
                search_student()
            elif choice == "4":
                update_student()
            elif choice == "5":
                delete_student()
            elif choice == "6":
                print("\n  Goodbye! All data has been saved.\n")
                log("System exited by user.")
                break
            else:
                print("  ⚠  Please enter a number between 1 and 6.")
                log(f"Invalid menu choice: {choice}", "warning")

        except InvalidInputError as e:
            print(f"\n  ✗  {e}")
            log(f"Invalid menu input: {e}", "warning")
        except KeyboardInterrupt:
            # Handles Ctrl+C gracefully
            print("\n\n  Program interrupted. Goodbye!")
            log("Program interrupted by user (Ctrl+C).")
            break


# Run the program
if __name__ == "__main__":
    main()