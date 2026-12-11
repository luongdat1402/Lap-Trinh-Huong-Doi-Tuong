from datetime import datetime
from typing import Dict, List, Optional
from models.person import Person
from patterns.observer import IObserver


class Student(Person, IObserver):
    """Lớp Học viên: kế thừa Person và hiện thực giao diện IObserver."""

    def __init__(
        self,
        person_id: str,
        name: str,
        phone: str,
        email: str,
        student_code: str,
        attendance_count: int = 0,
        quiz_scores: Optional[List[float]] = None,
    ):
        super().__init__(person_id, name, phone, email)
        if not student_code or not student_code.strip():
            raise ValueError("Mã học viên không được để trống.")
        if attendance_count < 0:
            raise ValueError("Số buổi chuyên cần không được âm.")

        self._student_code = student_code.strip()
        self._attendance_count = attendance_count
        self._quiz_scores: List[float] = list(quiz_scores) if quiz_scores is not None else []
        self._notifications: List[Dict[str, str]] = []

    @property
    def student_code(self) -> str:
        return self._student_code

    @property
    def attendance_count(self) -> int:
        return self._attendance_count

    @property
    def quiz_scores(self) -> List[float]:
        return self._quiz_scores.copy()

    @property
    def notifications(self) -> List[Dict[str, str]]:
        return self._notifications.copy()

    def mark_attendance(self) -> None:
        """Điểm danh chuyên cần (+1 buổi)."""
        self._attendance_count += 1

    def record_quiz_score(self, score: float) -> None:
        """Ghi nhận điểm thi trắc nghiệm trong thang 0.0 - 10.0."""
        if not (0.0 <= score <= 10.0):
            raise ValueError("Điểm thi trắc nghiệm phải nằm trong khoảng từ 0.0 đến 10.0.")
        self._quiz_scores.append(round(float(score), 2))

    def get_average_score(self) -> float:
        """Tính điểm trung bình các bài kiểm tra trắc nghiệm."""
        if not self._quiz_scores:
            return 0.0
        return sum(self._quiz_scores) / len(self._quiz_scores)

    def load_notification(self, entry: Dict[str, str]) -> None:
        """Nạp lại thông báo đã lưu từ lịch sử (không ghi đè timestamp hiện tại)."""
        self._notifications.append(entry)

    def update(self, message: str) -> None:
        """Thực thi từ IObserver: Tự động nhận thông báo và lưu lịch sử cho Web UI."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self._notifications.insert(
            0,
            {
                "time": timestamp,
                "student": f"{self.name} ({self._student_code})",
                "message": message,
            },
        )
        print(f"   🔔 [Học viên {self.name} ({self._student_code})]: {message}")

    def display_info(self) -> None:
        """Hiển thị thông tin học viên ra Console (Đa hình)."""
        avg_score = self.get_average_score()
        print(
            f"Học viên: {self.name:<20} | Mã: {self._student_code:<7} "
            f"| Chuyên cần: {self._attendance_count:<2} buổi | ĐTB Quiz: {avg_score:.2f}"
        )

    def to_dict(self) -> Dict[str, object]:
        """Xuất dữ liệu học viên dạng từ điển phục vụ JSON/Drawer UI."""
        return {
            "person_id": self.person_id,
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "student_code": self.student_code,
            "attendance_count": self.attendance_count,
            "quiz_scores": self.quiz_scores,
            "average_score": round(self.get_average_score(), 2),
            "notifications": self.notifications,
        }
