class AcademicSystemError(Exception):
    """Kelas dasar untuk semua error di sistem akademik."""
    pass

class InvalidNIMError(AcademicSystemError):
    """Muncul jika format NIM salah."""
    pass

class InvalidGradeError(AcademicSystemError):
    """Muncul jika nilai/IPK di luar rentang 0.00 - 4.00."""
    pass

class CourseNotFoundError(AcademicSystemError):
    """Muncul jika kode mata kuliah tidak ditemukan."""
    pass

class DataStorageError(AcademicSystemError):
    """Muncul jika gagal membaca atau menyimpan file JSON."""
    pass