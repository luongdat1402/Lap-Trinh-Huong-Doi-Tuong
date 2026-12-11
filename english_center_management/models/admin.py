from models.person import Person


class Admin(Person):
    """Lớp Quản trị viên: kế thừa Person, đại diện ban điều hành trung tâm."""

    def __init__(
        self,
        person_id: str,
        name: str,
        phone: str,
        email: str,
        admin_code: str,
        department: str = "Ban Điều Hành Trung Tâm",
    ):
        super().__init__(person_id, name, phone, email)
        if not admin_code or not admin_code.strip():
            raise ValueError("Mã quản trị viên không được để trống.")

        self._admin_code = admin_code.strip()
        self._department = department.strip()

    @property
    def admin_code(self) -> str:
        return self._admin_code

    @property
    def department(self) -> str:
        return self._department

    def display_info(self) -> None:
        """Hiển thị thông tin quản trị viên ra Console (Đa hình)."""
        print(
            f"Quản trị viên: {self.name:<18} | Mã: {self._admin_code:<8} "
            f"| Phòng ban: {self._department}"
        )
