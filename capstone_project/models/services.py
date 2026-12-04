from models.domain import Student, Lecturer, Course, CourseEnrollment
from storage.persistence import DataPersistence
from exceptions.custom_exceptions import CourseNotFoundError, AcademicSystemError

class AcademicService:
    """Layanan utama pengatur bisnis proses akademik."""

    def __init__(self, storage: DataPersistence):
        self.storage = storage
        self.students: dict[str, Student] = {}
        self.lecturers: dict[str, Lecturer] = {}
        self.courses: dict[str, Course] = {}
        self.enrollments: list[CourseEnrollment] = []

    def register_student(self, student: Student):
        self.students[student.nim] = student
        print(f"[SUKSES] Mahasiswa {student.name} ({student.nim}) terdaftar.")

    def register_lecturer(self, lecturer: Lecturer):
        self.lecturers[lecturer.nidn] = lecturer
        print(f"[SUKSES] Dosen {lecturer.name} ({lecturer.nidn}) terdaftar.")

    def add_course(self, course: Course):
        self.courses[course.course_code] = course
        print(f"[SUKSES] Mata Kuliah {course.title} ({course.course_code}) ditambahkan.")

    def enroll_and_grade(self, nim: str, course_code: str, score: float):
        """Transaksi aman pendaftaran KRS dan input nilai."""
        print(f"\n--- Memproses KRS & Nilai: NIM {nim} -> Matkul {course_code} ---")
        try:
            if nim not in self.students:
                raise AcademicSystemError(f"Mahasiswa dengan NIM {nim} tidak ditemukan!")
            if course_code not in self.courses:
                raise CourseNotFoundError(f"Mata kuliah {course_code} tidak tersedia!")

            student = self.students[nim]
            course = self.courses[course_code]
            enrollment = CourseEnrollment(student=student, course=course, score=score)
            self.enrollments.append(enrollment)
        except AcademicSystemError as e:
            print(f"[GAGAL VALIDASI] {e}")
        else:
            print(f"[BERHASIL] {student.name} lulus/tercatat di {course.title} dengan nilai {score}.")
        finally:
            print("[LOG] Transaksi akademik selesai diproses.")

    def save_all(self):
        payload = {
            "students": [s.to_dict() for s in self.students.values()],
            "lecturers": [l.to_dict() for l in self.lecturers.values()],
            "courses": [c.to_dict() for c in self.courses.values()],
            "enrollments": [e.to_dict() for e in self.enrollments]
        }
        self.storage.save_data(payload)
        print("\n[STORAGE] Seluruh data berhasil disimpan ke JSON!")