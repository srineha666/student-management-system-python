from typing import List, Optional
from src.models import Student
from src.storage import StorageHandler


class StudentManager:
    """Implements modular CRUD operations and search functionality."""

    def __init__(self, storage: StorageHandler):
        self.storage = storage
        self.students: List[Student] = self.storage.load_all()

    def add_student(self, student: Student) -> bool:
        if self.get_by_id(student.student_id):
            return False
        self.students.append(student)
        self.storage.save_all(self.students)
        return True

    def get_all(self) -> List[Student]:
        return self.students

    def get_by_id(self, student_id: str) -> Optional[Student]:
        for student in self.students:
            if student.student_id.lower() == student_id.lower():
                return student
        return None

    def search_by_name(self, query: str) -> List[Student]:
        q = query.strip().lower()
        return [s for s in self.students if q in s.name.lower()]

    def update_student(
        self,
        student_id: str,
        name: Optional[str] = None,
        branch: Optional[str] = None,
        semester: Optional[int] = None,
        cgpa: Optional[float] = None,
    ) -> bool:
        student = self.get_by_id(student_id)
        if not student:
            return False

        if name:
            student.name = name
        if branch:
            student.branch = branch
        if semester is not None:
            student.semester = semester
        if cgpa is not None:
            student.cgpa = cgpa

        self.storage.save_all(self.students)
        return True

    def delete_student(self, student_id: str) -> bool:
        student = self.get_by_id(student_id)
        if not student:
            return False
        self.students.remove(student)
        self.storage.save_all(self.students)
        return True
