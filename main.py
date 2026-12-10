from src.models import Student
from src.storage import StorageHandler
from src.manager import StudentManager


def print_table(students):
    if not students:
        print("\n[!] No student records found.")
        return
    print("\n" + "-" * 72)
    print(f"{'ID':<12} | {'Name':<22} | {'Branch':<10} | {'Sem':<5} | {'CGPA':<6}")
    print("-" * 72)
    for s in students:
        print(f"{s.student_id:<12} | {s.name:<22} | {s.branch:<10} | {s.semester:<5} | {s.cgpa:<6.2f}")
    print("-" * 72)


def get_valid_float(prompt: str, min_val: float = 0.0, max_val: float = 10.0) -> float:
    while True:
        try:
            val = float(input(prompt))
            if min_val <= val <= max_val:
                return val
            print(f"[!] Enter a value between {min_val} and {max_val}.")
        except ValueError:
            print("[!] Invalid numeric input.")


def get_valid_int(prompt: str, min_val: int = 1, max_val: int = 8) -> int:
    while True:
        try:
            val = int(input(prompt))
            if min_val <= val <= max_val:
                return val
            print(f"[!] Enter an integer between {min_val} and {max_val}.")
        except ValueError:
            print("[!] Invalid integer input.")


def main():
    storage = StorageHandler("data/students.json")
    manager = StudentManager(storage)

    while True:
        print("\n=== STUDENT MANAGEMENT SYSTEM ===")
        print("1. Add New Student")
        print("2. View All Students")
        print("3. Search Student (by ID or Name)")
        print("4. Update Student Record")
        print("5. Delete Student Record")
        print("6. Exit")

        choice = input("\nSelect an option (1-6): ").strip()

        if choice == "1":
            sid = input("Student ID (e.g., 23A91A0501): ").strip()
            name = input("Full Name: ").strip()
            branch = input("Branch (e.g., CSE): ").strip().upper()
            sem = get_valid_int("Semester (1-8): ")
            cgpa = get_valid_float("CGPA (0.0 - 10.0): ")

            if not sid or not name:
                print("[!] Student ID and Name cannot be empty.")
                continue

            student = Student(sid, name, branch, sem, cgpa)
            if manager.add_student(student):
                print("[+] Student record saved successfully.")
            else:
                print(f"[!] Student with ID '{sid}' already exists.")

        elif choice == "2":
            print_table(manager.get_all())

        elif choice == "3":
            sub = input("Search by (1) ID or (2) Name: ").strip()
            if sub == "1":
                sid = input("Enter Student ID: ").strip()
                student = manager.get_by_id(sid)
                print_table([student] if student else [])
            elif sub == "2":
                query = input("Enter Name keyword: ").strip()
                print_table(manager.search_by_name(query))
            else:
                print("[!] Invalid search choice.")

        elif choice == "4":
            sid = input("Enter Student ID to update: ").strip()
            existing = manager.get_by_id(sid)
            if not existing:
                print("[!] Student not found.")
                continue

            print("Press Enter to keep current value.")
            name = input(f"Name [{existing.name}]: ").strip() or None
            branch = input(f"Branch [{existing.branch}]: ").strip().upper() or None
            sem_raw = input(f"Semester [{existing.semester}]: ").strip()
            cgpa_raw = input(f"CGPA [{existing.cgpa}]: ").strip()

            sem = int(sem_raw) if sem_raw.isdigit() else None
            cgpa = float(cgpa_raw) if cgpa_raw else None

            if manager.update_student(sid, name, branch, sem, cgpa):
                print("[+] Record updated.")

        elif choice == "5":
            sid = input("Enter Student ID to delete: ").strip()
            if manager.delete_student(sid):
                print("[+] Record deleted.")
            else:
                print("[!] Student ID not found.")

        elif choice == "6":
            print("Exiting application.")
            break
        else:
            print("[!] Invalid option. Choose between 1 and 6.")


if __name__ == "__main__":
    main()
