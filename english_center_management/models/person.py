from abc import ABC, abstractmethod


class Person(ABC):
    """Lớp trừu tượng cơ sở đại diện cho nhân sự và học viên trong trung tâm."""

    def __init__(self, person_id: str, name: str, phone: str, email: str):
        if not person_id or not person_id.strip():
            raise ValueError("Mã định danh (person_id) không được để trống.")
        if not name or not name.strip():
            raise ValueError("Họ tên không được để trống.")

        self._person_id = person_id.strip()
        self._name = name.strip()
        self._phone = phone.strip()
        self._email = email.strip()

    @property
    def person_id(self) -> str:
        return self._person_id

    @property
    def name(self) -> str:
        return self._name

    @property
    def phone(self) -> str:
        return self._phone

    @property
    def email(self) -> str:
        return self._email

    def update_contact(self, name: str, phone: str, email: str) -> None:
        """Cập nhật thông tin liên hệ với kiểm tra hợp lệ."""
        if not name or not name.strip():
            raise ValueError("Họ tên không được để trống.")
        self._name = name.strip()
        self._phone = phone.strip()
        self._email = email.strip()

    @abstractmethod
    def display_info(self) -> None:
        """Phương thức trừu tượng buộc các lớp dẫn xuất phải định nghĩa."""
        pass
