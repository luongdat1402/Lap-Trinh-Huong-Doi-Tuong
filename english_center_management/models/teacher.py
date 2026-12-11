from typing import Dict
from models.person import Person


class Teacher(Person):
    """Lớp Giảng viên: kế thừa Person, quản lý giờ dạy và công thức tính lương."""

    OVERTIME_THRESHOLD = 40.0
    OVERTIME_BONUS_RATE = 0.10

    def __init__(
        self,
        person_id: str,
        name: str,
        phone: str,
        email: str,
        teacher_code: str,
        hourly_rate: float,
        teaching_hours: float = 0.0,
    ):
        super().__init__(person_id, name, phone, email)
        if not teacher_code or not teacher_code.strip():
            raise ValueError("Mã giảng viên không được để trống.")
        if hourly_rate < 0:
            raise ValueError("Đơn giá giờ dạy không được âm.")
        if teaching_hours < 0:
            raise ValueError("Số giờ dạy không được âm.")

        self._teacher_code = teacher_code.strip()
        self._hourly_rate = float(hourly_rate)
        self._teaching_hours = float(teaching_hours)

    @property
    def teacher_code(self) -> str:
        return self._teacher_code

    @property
    def hourly_rate(self) -> float:
        return self._hourly_rate

    @property
    def teaching_hours(self) -> float:
        return self._teaching_hours

    def log_hours(self, hours: float) -> None:
        """Ghi nhận số giờ đứng lớp thực tế."""
        if hours <= 0:
            raise ValueError("Số giờ dạy phải lớn hơn 0.")
        self._teaching_hours += float(hours)

    def set_teaching_hours(self, hours: float) -> None:
        """Điều chỉnh lại tổng số giờ dạy khi cần sửa sai sót chấm công."""
        if hours < 0:
            raise ValueError("Tổng số giờ dạy không được âm.")
        self._teaching_hours = float(hours)

    def set_hourly_rate(self, rate: float) -> None:
        """Cập nhật đơn giá giờ dạy theo cấu hình của Admin."""
        if rate < 0:
            raise ValueError("Đơn giá giờ dạy không được âm.")
        self._hourly_rate = float(rate)

    def get_salary_breakdown(self) -> Dict[str, float]:
        """Trả về chi tiết các thành phần lương để dùng chung cho CLI và Web Drawer."""
        base_salary = self._teaching_hours * self._hourly_rate
        overtime_hours = max(0.0, self._teaching_hours - self.OVERTIME_THRESHOLD)
        overtime_bonus = overtime_hours * self._hourly_rate * self.OVERTIME_BONUS_RATE
        total_salary = base_salary + overtime_bonus
        return {
            "base_salary": base_salary,
            "overtime_hours": overtime_hours,
            "overtime_bonus": overtime_bonus,
            "total_salary": total_salary,
        }

    def calculate_salary(self) -> float:
        """
        Nghiệp vụ tính lương:
        - Lương cơ bản = Giờ dạy thực tế * Đơn giá theo giờ
        - Nếu giờ dạy > 40 giờ/tháng: thưởng thêm 10% phụ cấp cho phần giờ vượt định mức.
        """
        return self.get_salary_breakdown()["total_salary"]

    def display_info(self) -> None:
        """Hiển thị thông tin giảng viên và lương ra Console (Đa hình)."""
        salary = self.calculate_salary()
        print(
            f"Giảng viên: {self.name:<18} | Mã: {self._teacher_code:<8} "
            f"| Giờ dạy: {self._teaching_hours:>5.1f}h | Lương nhận: {salary:>12,.0f} VND"
        )

    def to_dict(self) -> Dict[str, object]:
        """Xuất dữ liệu giảng viên dạng từ điển phục vụ JSON/Drawer UI."""
        breakdown = self.get_salary_breakdown()
        return {
            "person_id": self.person_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "teacher_code": self.teacher_code,
            "hourly_rate": self.hourly_rate,
            "teaching_hours": round(self.teaching_hours, 1),
            "base_salary": breakdown["base_salary"],
            "overtime_hours": round(breakdown["overtime_hours"], 1),
            "overtime_bonus": breakdown["overtime_bonus"],
            "total_salary": breakdown["total_salary"],
        }
