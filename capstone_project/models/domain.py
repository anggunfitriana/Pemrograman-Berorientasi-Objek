import json
from models.base import User
from exceptions.custom_exceptions import InvalidNIMError, InvalidGradeError

class Student(User):
    """Kelas Mahasiswa turunan dari User."""

    def __init__(self, nim: str, name: str, gpa: float = 0.0):
        if not self.validate_nim(nim):
            raise InvalidNIMError(f"NIM '{nim}' tidak valid! Harus 8-10 digit angka.")
        super().__init__(user_id=nim, name=name)
        self.__gpa = 0.0
        self.gpa = gpa  # Memanggil setter untuk validasi

    @property
    def nim(self) -> str:
        return self.user_id

    @property
    def gpa(self) -> float:
        return self.__gpa

    @gpa.setter
    def gpa(self, value: float):
        if not (0.0 <= value <= 4.0):
            raise InvalidGradeError(f"IPK {value} tidak valid! Harus antara 0.00 sampai 4.00.")
        self.__gpa = round(float(value), 2)

    def get_role_permissions(self) -> list[str]:
        return ["VIEW_COURSES", "ENROLL_COURSE", "VIEW_GRADES"]

    @staticmethod
    def validate_nim(nim: str) -> bool:
        return nim.isdigit() and (8 <= len(nim) <= 10)

    @classmethod
    def from_json_string(cls, json_str: str):
        data = json.loads(json_str)
        return cls(nim=data["nim"], name=data["name"], gpa=data.get("gpa", 0.0))

    def to_dict(self) -> dict:
        return {"nim": self.nim, "name": self.name, "gpa": self.gpa}


class Lecturer(User):
    """Kelas Dosen turunan dari User."""

    def __init__(self, nidn: str, name: str, department: str):
        super().__init__(user_id=nidn, name=name)
        self.department = department

    @property
    def nidn(self) -> str:
        return self.user_id

    def get_role_permissions(self) -> list[str]:
        return ["CREATE_COURSE", "INPUT_GRADES", "MANAGE_SYLLABUS"]

    def to_dict(self) -> dict:
        return {"nidn": self.nidn, "name": self.name, "department": self.department}

class SyllabusModule:
    """Bagian dari Course (Composition)."""

    def __init__(self, week: int, topic: str):
        self.week = week
        self.topic = topic

    def to_dict(self) -> dict:
        return {"week": self.week, "topic": self.topic}


class Course:
    """Kelas Mata Kuliah dengan relasi Composition ke SyllabusModule."""

    def __init__(self, course_code: str, title: str, credits: int, lecturer: Lecturer):
        self.course_code = course_code
        self.title = title
        self.credits = credits
        self.lecturer = lecturer
        self.syllabus: list[SyllabusModule] = []

    def add_syllabus(self, week: int, topic: str):
        # Composition: objek SyllabusModule dibuat langsung di dalam Course
        module = SyllabusModule(week, topic)
        self.syllabus.append(module)

    def to_dict(self) -> dict:
        return {
            "course_code": self.course_code,
            "title": self.title,
            "credits": self.credits,
            "lecturer_nidn": self.lecturer.nidn,
            "syllabus": [m.to_dict() for m in self.syllabus]
        }


class CourseEnrollment:
    """Relasi Aggregation antara Student dan Course."""

    def __init__(self, student: Student, course: Course, score: float = 0.0):
        self.student = student
        self.course = course
        self.__score = 0.0
        self.score = score

    @property
    def score(self) -> float:
        return self.__score

    @score.setter
    def score(self, value: float):
        if not (0.0 <= value <= 4.0):
            raise InvalidGradeError(f"Nilai mata kuliah {value} tidak valid! Harus 0.00 - 4.00.")
        self.__score = round(float(value), 2)

    def to_dict(self) -> dict:
        return {
            "student_nim": self.student.nim,
            "course_code": self.course.course_code,
            "score": self.score
        }