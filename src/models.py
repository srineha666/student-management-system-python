from dataclasses import dataclass, asdict
from typing import Dict, Any


@dataclass
class Student:
    student_id: str
    name: str
    branch: str
    semester: int
    cgpa: float

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Student":
        return cls(
            student_id=str(data["student_id"]),
            name=str(data["name"]),
            branch=str(data["branch"]),
            semester=int(data["semester"]),
            cgpa=float(data["cgpa"]),
        )
