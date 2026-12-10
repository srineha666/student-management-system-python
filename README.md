# Student Management System (Python)

A modular command-line Student Management System built in Python using object-oriented data structures and persistent JSON file handling.

## Key Features
- **Modular Architecture:** Separated concerns across data models (`models.py`), storage persistence (`storage.py`), and business logic (`manager.py`).
- **Full CRUD Support:** Create, retrieve, update, and delete student academic records with duplicate ID prevention.
- **Fast Search:** Case-insensitive lookup by unique Student ID or partial Name matching.
- **Data Validation:** Enforces valid CGPA bounds, semester ranges, and structured JSON serialization.

## Project Structure
```text
student-management-system-python/
├── data/               # Persistent JSON storage
├── src/
│   ├── models.py       # Student dataclass & serialization
│   ├── storage.py      # File handling & error recovery
│   └── manager.py      # CRUD & search operations
└── main.py             # Interactive CLI interface
