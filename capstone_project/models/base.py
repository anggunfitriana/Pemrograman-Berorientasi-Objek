from abc import ABC, abstractmethod

class User(ABC):
    """Kelas induk abstrak untuk semua pengguna sistem akademik."""

    def __init__(self, user_id: str, name: str):
        self.user_id = user_id
        self.name = name

    @abstractmethod
    def get_role_permissions(self) -> list[str]:
        """Metode wajib yang harus diisi ulang oleh kelas anak."""
        pass

    def __str__(self) -> str:
        return f"[{self.user_id}] {self.name}"