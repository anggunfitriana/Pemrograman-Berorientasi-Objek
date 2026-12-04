from models.domain import Student, Lecturer, Course
from models.services import AcademicService
from storage.persistence import DataPersistence
from exceptions.custom_exceptions import AcademicSystemError

def main():
    print("=== SMART ACADEMIC & COURSE MANAGEMENT SYSTEM ===\n")
    storage = DataPersistence("data/app_data.json")
    service = AcademicService(storage)

    # 1. Registrasi Dosen & Mahasiswa
    dosen_pbo = Lecturer("19850101", "Dr. Budi Santoso", "Teknik Informatika")
    service.register_lecturer(dosen_pbo)

    mhs1 = Student("20240001", "Velintya", 3.85)
    mhs2 = Student.from_json_string('{"nim": "20240002", "name": "Jovi", "gpa": 3.70}')
    service.register_student(mhs1)
    service.register_student(mhs2)

    # 2. Buat Mata Kuliah & Silabus (Composition)
    matkul_pbo = Course("IF201", "Pemrograman Berorientasi Objek", 3, dosen_pbo)
    matkul_pbo.add_syllabus(1, "Konsep Kelas & Objek")
    matkul_pbo.add_syllabus(2, "Inheritance & Polymorphism")
    service.add_course(matkul_pbo)

    # 3. Simulasi Transaksi KRS Normal (Aggregation)
    service.enroll_and_grade("20240001", "IF201", 3.90)
    service.enroll_and_grade("20240002", "IF201", 3.75)

    # 4. Simulasi Uji Error (Edge Cases)
    print("\n=== UJI VALIDASI ERROR ===")
    # Tes A: Input nilai salah (> 4.00)
    service.enroll_and_grade("20240001", "IF201", 4.50)

    # Tes B: Input NIM salah (< 8 digit)
    try:
        mhs_salah = Student("12345", "Anonim", 3.0)
    except AcademicSystemError as e:
        print(f"[TERTANGKAP] Validasi NIM berjalan baik: {e}")

    # 5. Simpan seluruh data ke file JSON
    service.save_all()

if __name__ == "__main__":
    main()