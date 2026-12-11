from typing import List, Optional
from models.student import Student
from models.teacher import Teacher
from patterns.observer import IObserver, ISubject


class Course(ISubject):
    """Lớp Khóa học: Subject trong Observer Pattern, Aggregation với Student."""

    def __init__(
        self,
        course_id: str,
        course_name: str,
        fee: float,
        teacher: Optional[Teacher] = None,
    ):
        self.course_id = course_id
        self.course_name = course_name
        self.fee = fee
        self.teacher = teacher
        self._students: List[Student] = []

    def attach(self, observer: IObserver) -> None:
        if observer not in self._students and isinstance(observer, Student):
            self._students.append(observer)

    def detach(self, observer: IObserver) -> None:
        if observer in self._students:
            self._students.remove(observer)

    def notify(self, message: str) -> None:
        for student in self._students:
            student.update(f"[{self.course_name}] {message}")

    def add_student(self, student: Student) -> None:
        self.attach(student)

    def remove_student(self, student: Student) -> None:
        self.detach(student)

    def get_students(self) -> List[Student]:
        return self._students.copy()

    def broadcast_announcement(self, message: str) -> None:
        """Phát thông báo chung tới toàn bộ học viên trong khóa."""
        self.notify(message)

    def announce_schedule_change(self, schedule_info: str) -> None:
        """Phát thông báo thay đổi lịch học."""
        self.notify(f"Lịch học được cập nhật: {schedule_info}")

    def announce_new_quiz(self, quiz_title: str) -> None:
        """Phát thông báo bài tập trắc nghiệm mới."""
        self.notify(f"Bài tập trắc nghiệm mới đã mở: {quiz_title}")
