import re
import os

# ──────────────────────────────────────────────
#  FILE SETUP  →  saves to students.txt (opens in Notepad)
# ──────────────────────────────────────────────
DATA_FILE = "students.txt"
SEPARATOR = "|"   # column separator inside the file

HEADER = f"{'ID':<5}{SEPARATOR}{'Name':<20}{SEPARATOR}{'Age':<5}{SEPARATOR}{'Email':<30}{SEPARATOR}{'Course':<20}"
DIVIDER = "-" * 85


# ──────────────────────────────────────────────
#  READ / WRITE  (plain text)
# ──────────────────────────────────────────────
def load_students():
    """Read student records from the .txt file."""
    students = []
    if not os.path.exists(DATA_FILE):
        return students
    try:
        with open(DATA_FILE, "r") as f:
            lines = f.readlines()
        # Skip header lines (first 3 lines: title, header, divider)
        for line in lines[3:]:
            line = line.strip()
            if not line or line.startswith("-"):
                continue
            parts = line.split(SEPARATOR)
            if len(parts) == 5:
                students.append({
                    "id":     int(parts[0].strip()),
                    "name":   parts[1].strip(),
                    "age":    int(parts[2].strip()),
                    "email":  parts[3].strip(),
                    "course": parts[4].strip(),
                })
    except (IOError, ValueError) as e:
        print(f"[Error] Could not read data file: {e}")
    return students


def save_students(students):
    """Write all student records to students.txt in a Notepad-friendly table."""
    try:
        with open(DATA_FILE, "w") as f:
            f.write("STUDENT RECORD MANAGER\n")
            f.write(HEADER + "\n")
            f.write(DIVIDER + "\n")
            for s in students:
                row = (
                    f"{s['id']:<5}{SEPARATOR}"
                    f"{s['name']:<20}{SEPARATOR}"
                    f"{s['age']:<5}{SEPARATOR}"
                    f"{s['email']:<30}{SEPARATOR}"
                    f"{s['course']:<20}"
                )
                f.write(row + "\n")
        print(f"[Saved] Data written to '{DATA_FILE}' — open it in Notepad to view.")
    except IOError as e:
        print(f"[Error] Could not save data: {e}")


# ──────────────────────────────────────────────
#  VALIDATION
# ──────────────────────────────────────────────
def validate_email(email):
    """Validate email format using regex."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
    return re.match(pattern, email) is not None


def validate_age(age_str):
    """Ensure age is a positive whole number."""
    if not age_str.isdigit():
        raise ValueError("Age must be a whole number (e.g. 20).")
    age = int(age_str)
    if age < 1 or age > 120:
        raise ValueError("Age must be between 1 and 120.")
    return age


def validate_name(name):
    """Ensure name is non-empty and has only letters/spaces."""
    if not name.strip():
        raise ValueError("Name cannot be empty.")
    if not re.match(r'^[A-Za-z ]+$', name.strip()):
        raise ValueError("Name must contain only letters and spaces.")
    return name.strip()


# ──────────────────────────────────────────────
#  FEATURES
# ──────────────────────────────────────────────
def add_student(students):
    """Collect, validate, and save a new student."""
    print("\n--- Add New Student ---")
    try:
        name = validate_name(input("Enter Name       : "))

        age_input = input("Enter Age        : ")
        age = validate_age(age_input)

        email = input("Enter Email      : ").strip()
        if not validate_email(email):
            raise ValueError(f"'{email}' is not a valid email address.")

        course = input("Enter Course     : ").strip()
        if not course:
            raise ValueError("Course cannot be empty.")

        # Duplicate email check
        for s in students:
            if s["email"].lower() == email.lower():
                raise ValueError(f"Student with email '{email}' already exists.")

        # Auto-generate next ID
        next_id = max((s["id"] for s in students), default=0) + 1

        student = {
            "id":     next_id,
            "name":   name,
            "age":    age,
            "email":  email,
            "course": course,
        }
        students.append(student)
        save_students(students)
        print(f"\n✅ Student '{name}' added with ID {next_id}.")

    except ValueError as e:
        print(f"\n❌ Invalid Input: {e}")


def view_students(students):
    """Print all records to the console."""
    print("\n--- All Student Records ---")
    if not students:
        print("No records found.")
        return
    print(f"\n{HEADER}")
    print(DIVIDER)
    for s in students:
        print(
            f"{s['id']:<5}{SEPARATOR}"
            f"{s['name']:<20}{SEPARATOR}"
            f"{s['age']:<5}{SEPARATOR}"
            f"{s['email']:<30}{SEPARATOR}"
            f"{s['course']:<20}"
        )


def search_student(students):
    """Search by name or email (case-insensitive)."""
    print("\n--- Search Student ---")
    query = input("Enter Name or Email to search: ").strip().lower()
    if not query:
        print("❌ Search term cannot be empty.")
        return

    results = [
        s for s in students
        if query in s["name"].lower() or query in s["email"].lower()
    ]

    if not results:
        print("No matching students found.")
    else:
        print(f"\nFound {len(results)} result(s):\n")
        print(f"{HEADER}")
        print(DIVIDER)
        for s in results:
            print(
                f"{s['id']:<5}{SEPARATOR}"
                f"{s['name']:<20}{SEPARATOR}"
                f"{s['age']:<5}{SEPARATOR}"
                f"{s['email']:<30}{SEPARATOR}"
                f"{s['course']:<20}"
            )


def delete_student(students):
    """Remove a student record by ID."""
    print("\n--- Delete Student ---")
    try:
        sid = int(input("Enter Student ID to delete: "))
        for i, s in enumerate(students):
            if s["id"] == sid:
                confirm = input(f"Delete '{s['name']}'? (yes/no): ").strip().lower()
                if confirm == "yes":
                    students.pop(i)
                    save_students(students)
                    print(f"✅ Student ID {sid} deleted.")
                else:
                    print("Deletion cancelled.")
                return
        print(f"❌ No student found with ID {sid}.")
    except ValueError:
        print("❌ Please enter a valid numeric ID.")


# ──────────────────────────────────────────────
#  MENU
# ──────────────────────────────────────────────
def show_menu():
    print("\n" + "=" * 40)
    print("     STUDENT RECORD MANAGER")
    print("=" * 40)
    print("  1. Add Student")
    print("  2. View All Students")
    print("  3. Search Student")
    print("  4. Delete Student")
    print("  5. Exit")
    print("=" * 40)


def main():
    students = load_students()
    print("Welcome to Student Record Manager!")
    print(f"Data file: {os.path.abspath(DATA_FILE)}")

    while True:
        show_menu()
        try:
            choice = input("Enter your choice (1-5): ").strip()

            if choice == "1":
                add_student(students)
            elif choice == "2":
                view_students(students)
            elif choice == "3":
                search_student(students)
            elif choice == "4":
                delete_student(students)
            elif choice == "5":
                print("\nGoodbye! 👋")
                break
            else:
                print("❌ Invalid choice. Please enter a number between 1 and 5.")

        except KeyboardInterrupt:
            print("\n\nExiting... Goodbye!")
            break


if __name__ == "__main__":
    main()
