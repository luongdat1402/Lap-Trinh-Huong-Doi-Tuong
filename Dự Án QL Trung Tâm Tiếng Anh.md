# TÀI LIỆU ĐẶC TẢ KỸ THUẬT & HƯỚNG DẪN DỰ ÁN OOP
## HỆ THỐNG QUẢN LÝ TRUNG TÂM TIẾNG ANH (PYTHON + WEB FLASK/CSS)

---

## 1. TỔNG QUAN & CẤU TRÚC THƯ MỤC DỰ ÁN

Dự án **Hệ thống Quản lý Trung tâm Tiếng Anh** được thiết kế nhằm đáp ứng đầy đủ và vượt mức các tiêu chí của Rubric môn Lập trình Hướng đối tượng (OOP): hiện thực hóa chuẩn mực 4 tính chất OOP, triển khai Design Pattern, xử lý nghiệp vụ thực tế, thuật toán nâng cao, lưu trữ dữ liệu bền vững và tích hợp **Giao diện Web có chiều sâu (Flask + HTML/CSS + JS Drawer/Modal)** song song với chế độ Console CLI.

### 1.1 Mục tiêu chính của dự án
*   **Hiện thực hóa 4 đặc trưng OOP**: Trừu tượng (`Person`), Đóng gói (`@property`, kiểm tra dữ liệu đầu vào), Kế thừa (`Student`, `Teacher`, `Admin`), và Đa hình (`display_info()`).
*   **Quan hệ giữa các lớp**: Thể hiện rõ quan hệ **Aggregation** giữa `Course` và `Student`, quan hệ **Association** giữa `Course` với `Teacher` và `ScheduleSlot`.
*   **Ứng dụng Design Pattern chuẩn**: Triển khai **Observer Pattern** để tự động phát thông báo lịch học, bài tập mới tới toàn bộ học viên đã đăng ký.
*   **Xử lý nghiệp vụ & Phân quyền**: Quản lý điểm danh chuyên cần của học viên, tự động tính lương giảng viên theo số giờ đứng lớp (có phụ cấp vượt định mức 40 giờ) và phân quyền 3 vai trò (**Admin / Giảng viên / Học viên**).
*   **Tính năng nâng cao**: Thuật toán phát hiện xung đột lịch học (Schedule Conflict Detection) và hệ thống sinh đề thi trắc nghiệm ngẫu nhiên từ file JSON kèm chấm điểm tự động.
*   **Lưu trữ bền vững (Data Persistence)**: Đọc và ghi toàn bộ thông tin học viên (bao gồm chuyên cần và điểm thi) bằng tệp tin CSV; quản lý ngân hàng câu hỏi, tài khoản phân quyền và dữ liệu trung tâm bằng JSON.
*   **Giao diện Web có chiều sâu (UI/UX)**:
    *   Trang **Login Glassmorphism** có lớp nền mô phỏng không gian quản lý trung tâm tiếng Anh trực quan, tích hợp nút đăng nhập nhanh theo từng vai trò để tiện demo.
    *   Tương tác **Drill-down (Drawer/Modal)** cho phép bấm sâu vào từng học viên, giảng viên, ca học để xem lịch sử chuyên cần, bảng điểm, chi tiết công thức lương.
    *   Bảng màu **Sage Green Pastel** (`#E5E8CE` & `#789575`) kết hợp typography **Be Vietnam Pro** sắc nét, không bị loãng.

### 1.2 Cấu trúc thư mục mã nguồn

```text
english_center_management/
│
├── models/
│   ├── __init__.py
│   ├── person.py            # Lớp trừu tượng Person
│   ├── student.py           # Lớp Student (kế thừa Person & IObserver)
│   ├── teacher.py           # Lớp Teacher (kế thừa Person, tính lương)
│   ├── admin.py             # Lớp Admin (kế thừa Person, quản trị hệ thống)
│   ├── course.py            # Lớp Course (ISubject, Aggregation với Student)
│   └── schedule.py          # Lớp ScheduleSlot (Quản lý khung giờ học)
│
├── patterns/
│   ├── __init__.py
│   └── observer.py          # Interface IObserver và ISubject
│
├── services/
│   ├── __init__.py
│   ├── conflict_checker.py  # Thuật toán kiểm tra xung đột lịch học
│   └── quiz_service.py      # Module đọc đề JSON, sinh đề & chấm điểm tự động
│
├── utils/
│   ├── __init__.py
│   └── csv_helper.py        # Đọc và ghi file CSV học viên (full dữ liệu)
│
├── data/
│   ├── students.csv         # File lưu trữ dữ liệu học viên
│   ├── questions.json       # Ngân hàng câu hỏi trắc nghiệm
│   └── users.json           # Dữ liệu mẫu tài khoản Admin, Giảng viên, Học viên
│
├── static/
│   └── css/
│       └── style.css        # File CSS hoàn chỉnh (Pastel Palette, Login Backdrop & Drawer)
│
├── templates/
│   ├── login.html           # Trang đăng nhập nền mô phỏng trung tâm + Demo Switcher
│   ├── base.html            # Layout chung (Sidebar phân quyền + Topbar + Detail Drawer)
│   ├── dashboard.html       # Trang tổng quan (4 thẻ KPI, thống kê lớp & Lịch tuần)
│   ├── students.html        # Quản lý học viên, thêm mới, Điểm danh & Drawer chi tiết
│   ├── teachers.html        # Quản lý giảng viên, chấm công, Bảng lương & Modal chi tiết
│   ├── notifications.html   # Phát thông báo & Nhật ký Observer Pattern
│   ├── schedule.html        # Thời khóa biểu, Kiểm tra trùng lịch & Chi tiết ca học
│   └── quiz.html            # Giao diện thi trắc nghiệm & Chấm điểm tự động
│
├── app.py                   # Web Server Flask (Session phân quyền + Routes)
├── main.py                  # Giao diện Console CLI (Chế độ dòng lệnh dự phòng)
├── requirements.txt         # Thư viện cần cài đặt (flask)
└── README.md                # Hướng dẫn chạy và báo cáo đề tài
```

---

## 2. THIẾT KẾ KIẾN TRÚC OOP (OBJECT-ORIENTED DESIGN)

### 2.1 Hiện thực 4 tính chất OOP

| Tính chất OOP | Cách thức hiện thực trong dự án |
| :--- | :--- |
| **Tính trừu tượng (Abstraction)** | Khai báo lớp trừu tượng `Person` kế thừa từ `abc.ABC` với phương thức thuần ảo `@abstractmethod def display_info()`. Không cho phép khởi tạo trực tiếp đối tượng `Person`. |
| **Tính đóng gói (Encapsulation)** | Các thuộc tính định danh và nghiệp vụ (`_person_id`, `_name`, `_attendance_count`, `_teaching_hours`, `_quiz_scores`, `_role_title`) được bảo vệ ở phạm vi protected/private, truy xuất thông qua `@property` và các phương thức có kiểm tra tính hợp lệ. |
| **Tính kế thừa (Inheritance)** | Ba lớp `Student`, `Teacher` và `Admin` cùng kế thừa thuộc tính cơ sở và hành vi từ `Person`, thể hiện rõ mối quan hệ "is-a" trong mô hình nhân sự trung tâm. |
| **Tính đa hình (Polymorphism)** | Cùng một phương thức `display_info()`, đối tượng `Student` hiển thị mã học viên, chuyên cần và ĐTB Quiz; `Teacher` hiển thị mã giảng viên, giờ dạy và bảng lương; `Admin` hiển thị mã quản trị và chức danh điều hành. |

### 2.2 Sơ đồ lớp (Mermaid Class Diagram)

```mermaid
classDiagram
    class IObserver {
        <<interface>>
        +update(message: str) void
    }

    class ISubject {
        <<interface>>
        +attach(observer: IObserver) void
        +detach(observer: IObserver) void
        +notify(message: str) void
    }

    class Person {
        <<abstract>>
        #_person_id: str
        #_name: str
        #_phone: str
        #_email: str
        +person_id str
        +name str
        +phone str
        +email str
        +display_info()* void
    }

    class Student {
        -_student_code: str
        -_attendance_count: int
        -_quiz_scores: list
        -_notifications: list
        +student_code str
        +attendance_count int
        +quiz_scores list
        +notifications list
        +mark_attendance() void
        +record_quiz_score(score: float) void
        +get_average_score() float
        +update(message: str) void
        +display_info() void
    }

    class Teacher {
        -_teacher_code: str
        -_hourly_rate: float
        -_teaching_hours: float
        +teacher_code str
        +teaching_hours float
        +hourly_rate float
        +log_hours(hours: float) void
        +calculate_salary() float
        +display_info() void
    }

    class Admin {
        -_admin_code: str
        -_department: str
        +admin_code str
        +department str
        +display_info() void
    }

    class ScheduleSlot {
        +course_id: str
        +day_of_week: str
        +start_time: time
        +end_time: time
        +room: str
        +teacher_code: str
        +conflicts_with(other: ScheduleSlot) tuple
    }

    class Course {
        +course_id: str
        +course_name: str
        +fee: float
        +teacher: Teacher
        -_students: list
        +add_student(student: Student) void
        +remove_student(student: Student) void
        +get_students() list
        +attach(observer: IObserver) void
        +detach(observer: IObserver) void
        +notify(message: str) void
        +broadcast_announcement(msg: str) void
        +announce_schedule_change(schedule_info: str) void
        +announce_new_quiz(quiz_title: str) void
    }

    Person <|-- Student
    Person <|-- Teacher
    Person <|-- Admin
    IObserver <|.. Student
    ISubject <|.. Course
    Course o-- Student : "Aggregation"
    Course --> Teacher : "Association"
    Course --> ScheduleSlot : "Has Schedule"
```

---

## 3. CÀI ĐẶT MẪU THIẾT KẾ OBSERVER (OBSERVER PATTERN)

### Mã nguồn: `patterns/observer.py`
```python
from abc import ABC, abstractmethod

class IObserver(ABC):
    """Giao diện dành cho đối tượng quan sát (Observer)"""
    @abstractmethod
    def update(self, message: str) -> None:
        """Nhận và xử lý thông báo gửi đến từ Subject"""
        pass

class ISubject(ABC):
    """Giao diện dành cho đối tượng phát thông báo (Subject)"""
    @abstractmethod
    def attach(self, observer: IObserver) -> None:
        """Đăng ký đối tượng quan sát mới"""
        pass

    @abstractmethod
    def detach(self, observer: IObserver) -> None:
        """Hủy đăng ký đối tượng quan sát"""
        pass

    @abstractmethod
    def notify(self, message: str) -> None:
        """Gửi thông báo tới toàn bộ danh sách observers"""
        pass
```

---

## 4. CÀI ĐẶT CÁC LỚP THỰC THỂ CỐT LÕI (MODELS)

### 4.1 Lớp trừu tượng: `models/person.py`
```python
from abc import ABC, abstractmethod

class Person(ABC):
    def __init__(self, person_id: str, name: str, phone: str, email: str):
        self._person_id = person_id
        self._name = name
        self._phone = phone
        self._email = email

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

    @abstractmethod
    def display_info(self) -> None:
        """Phương thức trừu tượng buộc các lớp dẫn xuất phải định nghĩa"""
        pass
```

### 4.2 Lớp học viên: `models/student.py`
```python
from datetime import datetime
from typing import List, Optional, Dict
from models.person import Person
from patterns.observer import IObserver

class Student(Person, IObserver):
    def __init__(
        self,
        person_id: str,
        name: str,
        phone: str,
        email: str,
        student_code: str,
        attendance_count: int = 0,
        quiz_scores: Optional[List[float]] = None
    ):
        super().__init__(person_id, name, phone, email)
        self._student_code = student_code
        self._attendance_count = attendance_count
        self._quiz_scores: List[float] = quiz_scores if quiz_scores is not None else []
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
        """Điểm danh chuyên cần (+1 buổi)"""
        self._attendance_count += 1

    def record_quiz_score(self, score: float) -> None:
        """Ghi nhận điểm thi trắc nghiệm"""
        if 0.0 <= score <= 10.0:
            self._quiz_scores.append(score)

    def get_average_score(self) -> float:
        if not self._quiz_scores:
            return 0.0
        return sum(self._quiz_scores) / len(self._quiz_scores)

    def update(self, message: str) -> None:
        """Thực thi từ IObserver: Tự động nhận thông báo & lưu lịch sử cho Web UI"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self._notifications.insert(0, {
            "time": timestamp,
            "student": f"{self.name} ({self._student_code})",
            "message": message
        })
        print(f"   🔔 [Học viên {self.name} ({self._student_code})]: {message}")

    def display_info(self) -> None:
        avg_score = self.get_average_score()
        print(
            f"Học viên: {self.name:<20} | Mã: {self._student_code:<7} "
            f"| Chuyên cần: {self._attendance_count:<2} buổi | ĐTB Quiz: {avg_score:.2f}"
        )
```

### 4.3 Lớp giảng viên: `models/teacher.py`
```python
from models.person import Person

class Teacher(Person):
    def __init__(
        self,
        person_id: str,
        name: str,
        phone: str,
        email: str,
        teacher_code: str,
        hourly_rate: float,
        teaching_hours: float = 0.0
    ):
        super().__init__(person_id, name, phone, email)
        self._teacher_code = teacher_code
        self._hourly_rate = hourly_rate
        self._teaching_hours = teaching_hours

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
        """Ghi nhận số giờ đứng lớp thực tế"""
        if hours <= 0:
            raise ValueError("Số giờ dạy phải lớn hơn 0.")
        self._teaching_hours += hours

    def calculate_salary(self) -> float:
        """
        Nghiệp vụ tính lương:
        - Lương cơ bản = Giờ dạy thực tế * Đơn giá theo giờ
        - Nếu giờ dạy > 40 giờ/tháng: thưởng thêm 10% phụ cấp cho phần giờ vượt định mức.
        """
        base_salary = self._teaching_hours * self._hourly_rate
        if self._teaching_hours > 40.0:
            bonus = (self._teaching_hours - 40.0) * self._hourly_rate * 0.10
            return base_salary + bonus
        return base_salary

    def display_info(self) -> None:
        salary = self.calculate_salary()
        print(
            f"Giảng viên: {self.name:<18} | Mã: {self._teacher_code:<8} "
            f"| Giờ dạy: {self._teaching_hours:>5.1f}h | Lương nhận: {salary:>12,.0f} VND"
        )
```

### 4.4 Lớp quản trị viên: `models/admin.py`
```python
from models.person import Person

class Admin(Person):
    def __init__(
        self,
        person_id: str,
        name: str,
        phone: str,
        email: str,
        admin_code: str,
        department: str = "Ban Điều Hành Trung Tâm"
    ):
        super().__init__(person_id, name, phone, email)
        self._admin_code = admin_code
        self._department = department

    @property
    def admin_code(self) -> str:
        return self._admin_code

    @property
    def department(self) -> str:
        return self._department

    def display_info(self) -> None:
        print(
            f"Quản trị viên: {self.name:<18} | Mã: {self._admin_code:<8} "
            f"| Phòng ban: {self._department}"
        )
```

### 4.5 Lớp lịch học: `models/schedule.py`
```python
from datetime import time
from typing import Tuple

class ScheduleSlot:
    def __init__(
        self,
        day_of_week: str,
        start_time: str,
        end_time: str,
        room: str,
        teacher_code: str,
        course_id: str = ""
    ):
        self.course_id = course_id
        self.day_of_week = day_of_week.strip()
        self.start_time = self._parse_time(start_time)
        self.end_time = self._parse_time(end_time)
        self.room = room.strip()
        self.teacher_code = teacher_code.strip()

        if self.start_time >= self.end_time:
            raise ValueError("Thời gian bắt đầu phải nhỏ hơn thời gian kết thúc.")

    @staticmethod
    def _parse_time(time_str: str) -> time:
        h, m = map(int, time_str.strip().split(':'))
        return time(hour=h, minute=m)

    def conflicts_with(self, other: 'ScheduleSlot') -> Tuple[bool, str]:
        if self.day_of_week.lower() != other.day_of_week.lower():
            return False, ""

        time_overlap = (self.start_time < other.end_time) and (self.end_time > other.start_time)
        if not time_overlap:
            return False, ""

        if self.room.lower() == other.room.lower():
            return True, (
                f"Trùng phòng học '{self.room}' vào {self.day_of_week} "
                f"({self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')})"
            )

        if self.teacher_code.lower() == other.teacher_code.lower():
            return True, (
                f"Giảng viên '{self.teacher_code}' bị trùng lịch dạy vào {self.day_of_week} "
                f"({self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')})"
            )

        return False, ""

    def __str__(self) -> str:
        return (
            f"{self.day_of_week} ({self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')}) "
            f"| Phòng: {self.room} | GV: {self.teacher_code}"
        )
```

### 4.6 Lớp khóa học: `models/course.py`
```python
from typing import List, Optional
from models.student import Student
from models.teacher import Teacher
from patterns.observer import ISubject, IObserver

class Course(ISubject):
    def __init__(self, course_id: str, course_name: str, fee: float, teacher: Optional[Teacher] = None):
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
        """Phát thông báo chung tới toàn bộ học viên trong khóa"""
        self.notify(message)

    def announce_schedule_change(self, schedule_info: str) -> None:
        self.notify(f"Lịch học được cập nhật: {schedule_info}")

    def announce_new_quiz(self, quiz_title: str) -> None:
        self.notify(f"Bài tập trắc nghiệm mới đã mở: {quiz_title}")
```

---

## 5. THUẬT TOÁN & TÍNH NĂNG NÂNG CAO

### 5.1 Thuật toán kiểm tra xung đột lịch học: `services/conflict_checker.py`

Hai slot thời gian $[S_1, E_1]$ và $[S_2, E_2]$ bị đụng độ khi và chỉ khi:
$$\text{Conflict} \iff (S_1 < E_2) \land (E_1 > S_2) \land (\text{Cùng thứ}) \land (\text{Cùng phòng hoặc Cùng giáo viên})$$

```python
from typing import List, Tuple
from models.schedule import ScheduleSlot

class ConflictChecker:
    @staticmethod
    def validate_new_slot(existing_slots: List[ScheduleSlot], new_slot: ScheduleSlot) -> Tuple[bool, str]:
        for slot in existing_slots:
            is_conflict, reason = slot.conflicts_with(new_slot)
            if is_conflict:
                return False, reason
        return True, "Hợp lệ, không có xung đột lịch học."
```

### 5.2 Module sinh đề trắc nghiệm & chấm điểm tự động: `services/quiz_service.py`
```python
import json
import os
import random
from typing import List
from models.student import Student

class Question:
    def __init__(self, content: str, options: List[str], correct_idx: int):
        self.content = content
        self.options = options
        self.correct_idx = correct_idx

    def is_correct(self, user_answer_idx: int) -> bool:
        return user_answer_idx == self.correct_idx

class QuizService:
    def __init__(self, questions_file: str = os.path.join("data", "questions.json")):
        self.questions_file = questions_file
        self.question_bank: List[Question] = self._load_questions()

    def _load_questions(self) -> List[Question]:
        if os.path.exists(self.questions_file):
            with open(self.questions_file, mode='r', encoding='utf-8') as f:
                raw_data = json.load(f)
                return [
                    Question(item["content"], item["options"], item["correct_idx"])
                    for item in raw_data
                ]
        return [
            Question("Choose the correct form: She _____ to the cinema yesterday.", ["go", "goes", "went", "gone"], 2),
            Question("Identify the synonym of 'Significant':", ["Trivial", "Important", "Minute", "Ordinary"], 1),
            Question("Fill in the blank: If I _____ you, I would take that course.", ["am", "was", "were", "be"], 2)
        ]

    def generate_quiz(self, num_questions: int = 3) -> List[Question]:
        num_questions = min(num_questions, len(self.question_bank))
        return random.sample(self.question_bank, num_questions)

    def grade_answers(self, student: Student, questions: List[Question], user_answers: List[int]) -> float:
        """Chấm điểm tự động (dùng chung cho Web UI và CLI)"""
        correct_count = sum(
            1 for q, ans in zip(questions, user_answers) if q.is_correct(ans)
        )
        final_score = round((correct_count / len(questions)) * 10.0, 2) if questions else 0.0
        student.record_quiz_score(final_score)
        return final_score
```

---

## 6. DỮ LIỆU MẪU & LƯU TRỮ BỀN VỮNG (DATA & PERSISTENCE)

### 6.1 Dữ liệu mẫu Học viên: `data/students.csv`
```csv
person_id,name,phone,email,student_code,attendance_count,quiz_scores
S001,Nguyen Van An,0901234567,an.nguyen@email.com,HV101,4,8.50;9.00
S002,Tran Thi Binh,0912345678,binh.tran@email.com,HV102,3,7.50
S003,Le Hoang Nam,0923456789,nam.le@email.com,HV103,1,6.67
```

### 6.2 Dữ liệu mẫu Tài khoản Admin, Giảng viên & Học viên: `data/users.json`
```json
[
  {
    "username": "admin",
    "password": "123",
    "role": "ADMIN",
    "person_id": "AD01",
    "name": "Trần Minh Quản",
    "phone": "0901000999",
    "email": "admin@englishcenter.edu.vn",
    "admin_code": "ADM01",
    "department": "Giám đốc Điều hành Trung tâm"
  },
  {
    "username": "david.ielts",
    "password": "123",
    "role": "TEACHER",
    "person_id": "T01",
    "name": "Mr. David Miller",
    "phone": "0909001122",
    "email": "david@center.edu.vn",
    "teacher_code": "GV_IELTS",
    "hourly_rate": 350000,
    "teaching_hours": 45.0
  },
  {
    "username": "sarah.toeic",
    "password": "123",
    "role": "TEACHER",
    "person_id": "T02",
    "name": "Ms. Sarah Nguyen",
    "phone": "0909003344",
    "email": "sarah@center.edu.vn",
    "teacher_code": "GV_TOEIC",
    "hourly_rate": 280000,
    "teaching_hours": 32.0
  },
  {
    "username": "hv101",
    "password": "123",
    "role": "STUDENT",
    "person_id": "S001",
    "name": "Nguyen Van An",
    "phone": "0901234567",
    "email": "an.nguyen@email.com",
    "student_code": "HV101"
  }
]
```

### 6.3 Ngân hàng câu hỏi trắc nghiệm: `data/questions.json`
```json
[
  {
    "content": "Choose the correct form: She _____ to the cinema yesterday.",
    "options": ["go", "goes", "went", "gone"],
    "correct_idx": 2
  },
  {
    "content": "Identify the synonym of 'Significant':",
    "options": ["Trivial", "Important", "Minute", "Ordinary"],
    "correct_idx": 1
  },
  {
    "content": "Fill in the blank: If I _____ you, I would take that course.",
    "options": ["am", "was", "were", "be"],
    "correct_idx": 2
  },
  {
    "content": "Which word is an adverb?",
    "options": ["Quick", "Quickly", "Quicker", "Quickness"],
    "correct_idx": 1
  },
  {
    "content": "Choose the antonym of 'Expand':",
    "options": ["Contract", "Enlarge", "Widen", "Grow"],
    "correct_idx": 0
  }
]
```

### 6.4 Module đọc/ghi CSV: `utils/csv_helper.py`
```python
import csv
import os
from typing import List
from models.student import Student

class CSVHelper:
    @staticmethod
    def load_students_from_csv(file_path: str) -> List[Student]:
        students: List[Student] = []
        if not os.path.exists(file_path):
            return students

        with open(file_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                scores_raw = row.get('quiz_scores', '').strip()
                scores = [float(x) for x in scores_raw.split(';') if x.strip()] if scores_raw else []
                attendance = int(row.get('attendance_count', 0) or 0)

                st = Student(
                    person_id=row['person_id'].strip(),
                    name=row['name'].strip(),
                    phone=row['phone'].strip(),
                    email=row['email'].strip(),
                    student_code=row['student_code'].strip(),
                    attendance_count=attendance,
                    quiz_scores=scores
                )
                students.append(st)
        return students

    @staticmethod
    def save_students_to_csv(file_path: str, students: List[Student]) -> None:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, mode='w', encoding='utf-8', newline='') as f:
            fieldnames = [
                'person_id', 'name', 'phone', 'email',
                'student_code', 'attendance_count', 'quiz_scores'
            ]
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            for st in students:
                scores_str = ";".join(f"{s:.2f}" for s in st.quiz_scores)
                writer.writerow({
                    'person_id': st.person_id,
                    'name': st.name,
                    'phone': st.phone,
                    'email': st.email,
                    'student_code': st.student_code,
                    'attendance_count': st.attendance_count,
                    'quiz_scores': scores_str
                })
```

---

## 7. GIAO DIỆN WEB CÓ CHIỀU SÂU & HỆ THỐNG CSS HOÀN CHỈNH

### 7.1 Kiến trúc trải nghiệm (UX Depth & Role Views)
1.  **Màn hình Đăng nhập (`templates/login.html`) có chiều sâu không gian:**
    *   **Lớp nền (Ambient Center Preview):** Hiển thị bản mô phỏng không gian quản lý trung tâm tiếng Anh trực quan phía sau (gồm các thẻ lớp IELTS/TOEIC, chỉ số chuyên cần, thông báo lớp học) phủ lớp mờ `backdrop-filter: blur(8px)` trên tông màu `#E5E8CE` và `#789575`.
    *   **Thẻ Login nổi ở trung tâm:** Form đăng nhập chuẩn + **Thanh chuyển đổi nhanh 3 vai trò Demo (1-Click Demo Login)** gồm: `Admin (Quản trị viên)`, `Giảng viên (Mr. David)`, `Học viên (HV101)` để giảng viên chấm đồ án có thể trải nghiệm ngay mọi góc nhìn mà không cần gõ mật khẩu.
2.  **Tương tác Drill-down (Bấm xem chi tiết mọi thực thể):**
    *   Tất cả các dòng trong bảng **Học viên**, **Giảng viên** và **Lịch học** đều có thể click vào (`tr.clickable-row`) để mở ngăn trượt chi tiết (**Detail Drawer / Modal**) bên phải màn hình:
        *   *Click Học viên:* Xem hồ sơ liên hệ, biểu đồ thanh điểm các bài Quiz đã làm, số buổi chuyên cần và hộp thư thông báo Observer riêng của học viên đó.
        *   *Click Giảng viên:* Xem chi tiết cách tính lương (Lương cơ bản + Phần thưởng `+10%` giờ vượt định mức `> 40h`).
        *   *Click Ca học:* Xem sĩ số lớp, phòng học, giảng viên đứng lớp và trạng thái xung đột.
3.  **Phân quyền giao diện theo vai trò (`session['role']`):**
    *   **Admin:** Toàn quyền truy cập Dashboard tổng, Quản lý học viên, Bảng lương giảng viên, Phát thông báo toàn lớp, Xếp lịch & Kiểm tra trùng lịch.
    *   **Teacher:** Xem lịch dạy của mình, chấm công giờ dạy (`log_hours`), điểm danh học viên và gửi thông báo bài tập tới lớp.
    *   **Student:** Xem hồ sơ chuyên cần/điểm số cá nhân, xem hộp thư thông báo Observer và làm bài thi trắc nghiệm trực tuyến.

### 7.2 Mã nguồn CSS hoàn chỉnh: `static/css/style.css`
```css
/* =========================================================
   ENGLISH CENTER MANAGEMENT - PASTEL DESIGN SYSTEM
   Colors: #E5E8CE (Pastel Light) & #789575 (Pastel Dark)
   Font: Be Vietnam Pro
   ========================================================= */
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap');

:root {
    --pastel-light: #E5E8CE;
    --pastel-light-soft: #F1F3E4;
    --pastel-dark: #789575;
    --pastel-dark-hover: #617B5E;
    --bg-body: #F6F7F0;
    --bg-card: #FFFFFF;
    --border-color: #DCE1CE;
    --text-main: #232B24;
    --text-muted: #5A665B;
    --text-on-dark: #FFFFFF;
    --success: #2F7D4C;
    --success-bg: #E6F4EA;
    --danger: #B91C1C;
    --danger-bg: #FDECEC;
    --radius: 12px;
    --shadow: 0 4px 16px rgba(35, 43, 36, 0.06);
}

* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

body {
    font-family: 'Be Vietnam Pro', -apple-system, BlinkMacSystemFont, sans-serif;
    background-color: var(--bg-body);
    color: var(--text-main);
    display: flex;
    min-height: 100vh;
    font-size: 14.5px;
    line-height: 1.6;
    -webkit-font-smoothing: antialiased;
}

h1, h2, h3 {
    color: var(--text-main);
    font-weight: 700;
    letter-spacing: -0.02em;
}

/* =========================================================
   LOGIN PAGE WITH AMBIENT CENTER PREVIEW BACKDROP
   ========================================================= */
.login-body {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 100%;
    min-height: 100vh;
    position: relative;
    overflow: hidden;
    background: linear-gradient(135deg, var(--pastel-light) 0%, #D5DEC4 50%, var(--pastel-dark) 100%);
}

/* Lớp nền mô phỏng Dashboard trung tâm tiếng Anh phía sau */
.login-ambient-preview {
    position: absolute;
    inset: 24px;
    display: grid;
    grid-template-columns: 240px 1fr;
    gap: 20px;
    opacity: 0.42;
    filter: blur(4px);
    pointer-events: none;
    user-select: none;
}

.ambient-sidebar {
    background: var(--pastel-light);
    border-radius: 16px;
    padding: 20px;
    border: 1px solid var(--border-color);
}

.ambient-main {
    display: flex;
    flex-direction: column;
    gap: 16px;
}

.ambient-cards {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
}

.ambient-box {
    background: rgba(255, 255, 255, 0.85);
    border-radius: 14px;
    padding: 20px;
    border: 1px solid var(--border-color);
}

/* Khung Login nổi ở trung tâm */
.login-card {
    position: relative;
    z-index: 10;
    width: 100%;
    max-width: 440px;
    background: rgba(255, 255, 255, 0.94);
    backdrop-filter: blur(12px);
    padding: 36px 32px;
    border-radius: 18px;
    box-shadow: 0 20px 45px rgba(35, 43, 36, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.8);
}

.login-header {
    text-align: center;
    margin-bottom: 24px;
}

.login-logo-badge {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 52px;
    height: 52px;
    background-color: var(--pastel-light);
    color: var(--pastel-dark);
    font-size: 1.5rem;
    border-radius: 14px;
    margin-bottom: 12px;
    border: 1px solid var(--border-color);
}

.demo-role-box {
    margin-top: 22px;
    padding-top: 18px;
    border-top: 1px dashed var(--border-color);
}

.demo-role-title {
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--text-muted);
    font-weight: 600;
    margin-bottom: 10px;
    text-align: center;
}

.demo-role-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 8px;
}

/* =========================================================
   SIDEBAR (#E5E8CE) & MAIN LAYOUT
   ========================================================= */
.sidebar {
    width: 265px;
    background-color: var(--pastel-light);
    color: var(--text-main);
    padding: 24px 16px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    position: fixed;
    height: 100vh;
    left: 0;
    top: 0;
    border-right: 1px solid var(--border-color);
}

.sidebar-brand {
    font-size: 1.15rem;
    font-weight: 700;
    color: var(--text-main);
    padding: 0 12px 18px;
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    gap: 10px;
}

.nav-menu {
    list-style: none;
    display: flex;
    flex-direction: column;
    gap: 6px;
}

.nav-link {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 11px 14px;
    color: var(--text-main);
    text-decoration: none;
    border-radius: 8px;
    font-weight: 500;
    transition: all 0.2s ease;
}

.nav-link:hover {
    background-color: rgba(120, 149, 117, 0.18);
}

.nav-link.active {
    background-color: var(--pastel-dark);
    color: var(--text-on-dark);
    font-weight: 600;
}

.sidebar-user-card {
    background-color: rgba(255, 255, 255, 0.72);
    border: 1px solid var(--border-color);
    border-radius: 10px;
    padding: 12px;
}

.main-wrapper {
    margin-left: 265px;
    flex: 1;
    padding: 32px 40px;
    max-width: calc(100% - 265px);
}

.page-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 28px;
}

.page-title {
    font-size: 1.65rem;
    font-weight: 700;
}

/* =========================================================
   KPI CARDS, TABLES & INTERACTIVE DRILL-DOWN ROWS
   ========================================================= */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 20px;
    margin-bottom: 28px;
}

.kpi-card {
    background: var(--bg-card);
    padding: 20px 24px;
    border-radius: var(--radius);
    box-shadow: var(--shadow);
    border: 1px solid var(--border-color);
    border-top: 4px solid var(--pastel-dark);
    transition: transform 0.15s ease;
}

.kpi-card:hover {
    transform: translateY(-2px);
}

.kpi-label {
    font-size: 0.85rem;
    color: var(--text-muted);
    font-weight: 600;
}

.kpi-value {
    font-size: 1.75rem;
    font-weight: 700;
    color: var(--pastel-dark);
    margin-top: 6px;
    font-variant-numeric: tabular-nums;
}

.card {
    background: var(--bg-card);
    border-radius: var(--radius);
    box-shadow: var(--shadow);
    border: 1px solid var(--border-color);
    padding: 24px;
    margin-bottom: 24px;
}

.card-title {
    font-size: 1.1rem;
    font-weight: 700;
    margin-bottom: 16px;
}

.table-responsive {
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
    text-align: left;
}

th {
    background-color: var(--pastel-light);
    color: var(--text-main);
    font-size: 0.78rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    padding: 12px 16px;
    border-bottom: 1px solid var(--border-color);
}

td {
    padding: 14px 16px;
    border-bottom: 1px solid var(--border-color);
    font-size: 0.92rem;
    font-variant-numeric: tabular-nums;
}

tr.clickable-row {
    cursor: pointer;
    transition: background-color 0.15s;
}

tr.clickable-row:hover td {
    background-color: var(--pastel-light-soft);
}

/* =========================================================
   DETAIL SLIDE-OVER DRAWER (BẤM VÀO ĐỂ XEM CHI TIẾT)
   ========================================================= */
.drawer-overlay {
    position: fixed;
    inset: 0;
    background: rgba(35, 43, 36, 0.35);
    backdrop-filter: blur(2px);
    display: none;
    justify-content: flex-end;
    z-index: 100;
}

.drawer-overlay.open {
    display: flex;
}

.drawer-panel {
    width: 100%;
    max-width: 440px;
    background: var(--bg-card);
    height: 100vh;
    padding: 28px;
    overflow-y: auto;
    border-left: 1px solid var(--border-color);
    box-shadow: -10px 0 30px rgba(35, 43, 36, 0.12);
}

.drawer-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding-bottom: 16px;
    border-bottom: 1px solid var(--border-color);
    margin-bottom: 20px;
}

/* =========================================================
   FORMS, BUTTONS (#789575), BADGES & ALERTS
   ========================================================= */
.form-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 16px;
    margin-bottom: 16px;
}

.form-group {
    margin-bottom: 14px;
}

.form-group label {
    display: block;
    font-size: 0.85rem;
    font-weight: 600;
    margin-bottom: 6px;
}

.form-control {
    width: 100%;
    padding: 10px 14px;
    border: 1px solid var(--border-color);
    border-radius: 8px;
    font-family: inherit;
    font-size: 0.92rem;
    color: var(--text-main);
    background-color: #FFFFFF;
    outline: none;
}

.form-control:focus {
    border-color: var(--pastel-dark);
    box-shadow: 0 0 0 3px rgba(120, 149, 117, 0.2);
}

.btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 8px;
    padding: 10px 18px;
    border-radius: 8px;
    font-family: inherit;
    font-weight: 600;
    font-size: 0.9rem;
    border: none;
    cursor: pointer;
    text-decoration: none;
    transition: all 0.2s;
}

.btn-primary {
    background-color: var(--pastel-dark);
    color: var(--text-on-dark);
}

.btn-primary:hover {
    background-color: var(--pastel-dark-hover);
}

.btn-secondary {
    background-color: var(--pastel-light);
    color: var(--text-main);
    border: 1px solid var(--border-color);
}

.btn-secondary:hover {
    background-color: #DCE0C0;
}

.btn-sm {
    padding: 6px 12px;
    font-size: 0.82rem;
}

.badge {
    display: inline-block;
    padding: 4px 10px;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
}

.badge-success {
    background-color: var(--success-bg);
    color: var(--success);
}

.badge-primary {
    background-color: var(--pastel-light);
    color: var(--text-main);
    border: 1px solid var(--border-color);
}

.alert {
    padding: 14px 18px;
    border-radius: 8px;
    margin-bottom: 20px;
    font-weight: 500;
}

.alert-success {
    background-color: var(--success-bg);
    color: var(--success);
    border-left: 4px solid var(--success);
}

.alert-danger {
    background-color: var(--danger-bg);
    color: var(--danger);
    border-left: 4px solid var(--danger);
}

.notification-item {
    padding: 12px 16px;
    border-left: 4px solid var(--pastel-dark);
    background-color: var(--pastel-light-soft);
    border-radius: 0 8px 8px 0;
    margin-bottom: 10px;
}

.quiz-card {
    border: 1px solid var(--border-color);
    border-radius: 10px;
    padding: 18px;
    margin-bottom: 16px;
    background: #FFFFFF;
}

.quiz-option {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 14px;
    border: 1px solid var(--border-color);
    border-radius: 8px;
    margin-top: 8px;
    cursor: pointer;
}

.quiz-option:hover {
    background-color: var(--pastel-light-soft);
    border-color: var(--pastel-dark);
}
```

### 7.3 Web Controller Flask: `app.py`
*   `GET /login`, `POST /login`, `POST /login/demo/<role>`, `GET /logout`: Hiển thị trang `login.html` với nền mờ trung tâm tiếng Anh, hỗ trợ đăng nhập bằng `data/users.json` hoặc bấm 1 nút chuyển nhanh qua vai trò `ADMIN`, `TEACHER`, `STUDENT`.
*   `GET /` (`dashboard.html`): Trang tổng quan hiển thị 4 thẻ KPI, thông tin khóa học `IELTS Intensive 6.5+`, và bảng lịch học trong tuần.
*   `GET /students`, `POST /students/add`, `POST /students/attend/<student_code>` (`students.html`): Danh sách học viên có `.clickable-row` (bấm vào mở `.drawer-panel` xem chi tiết lịch sử điểm Quiz & hộp thư Observer), nút `+1 Điểm danh` và form thêm học viên tự động lưu vào `data/students.csv`.
*   `GET /teachers`, `POST /teachers/log-hours/<teacher_code>` (`teachers.html`): Bảng lương giảng viên (Admin xem toàn bộ, Teacher xem bảng lương của mình), bấm vào dòng giảng viên mở `.drawer-panel` xem chi tiết công thức lương cơ bản + phần thưởng `+10%` giờ vượt `40h`.
*   `GET /notifications`, `POST /notifications/send` (`notifications.html`): Gửi thông báo qua `Course.broadcast_announcement()` và xem trực tiếp luồng thông báo đẩy tới từng `Student` (Observer Pattern).
*   `GET /schedule`, `POST /schedule/add` (`schedule.html`): Bảng thời khóa biểu + Form xếp lịch gọi `ConflictChecker.validate_new_slot()`.
*   `GET /quiz`, `POST /quiz/submit` (`quiz.html`): Thi trắc nghiệm ngẫu nhiên đọc từ `data/questions.json`, tự chấm điểm thang 10 và lưu thẳng vào `data/students.csv`.

---

## 8. HƯỚNG DẪN CÀI ĐẶT & KỊCH BẢN DEMO BÁO CÁO

### 8.1 Cài đặt & Khởi chạy
1.  **Cài đặt Flask**:
    ```bash
    pip install flask
    ```
2.  **Chạy giao diện Web hoàn chỉnh**:
    ```bash
    python app.py
    ```
    Mở trình duyệt tại `http://127.0.0.1:5000` (mặc định mở màn hình Login nền mờ trung tâm tiếng Anh; có sẵn nút **Đăng nhập nhanh: Admin / Giảng viên / Học viên**).
3.  *(Tùy chọn)* **Chạy chế độ Console CLI**:
    ```bash
    python main.py
    ```

### 8.2 Kịch bản Demo thuyết trình với Giảng viên (Rubric Checklist)
1.  **Demo Phân quyền & Giao diện có chiều sâu**: Từ trang Login nền mờ trung tâm, bấm **Đăng nhập nhanh Admin** để xem toàn cảnh trung tâm; click trực tiếp vào một dòng học viên hoặc giảng viên để mở ngăn trượt chi tiết (Drawer).
2.  **Demo 4 tính chất OOP**: Giải thích lớp trừu tượng `Person` và các lớp dẫn xuất `Student`, `Teacher`, `Admin` cùng phương thức đa hình `display_info()`.
3.  **Demo Nghiệp vụ Lương & Chuyên cần**: Cộng giờ dạy vượt mốc `40h` cho giảng viên để thấy thưởng `10%` tự động tính; bấm `+1 Điểm danh` cho học viên và kiểm tra file `data/students.csv`.
4.  **Demo Observer Pattern**: Vào mục **Thông báo**, gửi thông báo mới để thấy từng học viên nhận tin nhắn đẩy ngay lập tức.
5.  **Demo Thuật toán trùng lịch & Trắc nghiệm JSON**: Thử xếp trùng lịch `Monday 19:00-20:30` tại `Room_201` để thấy cảnh báo xung đột, và cho học viên làm bài thi trắc nghiệm tự động chấm điểm.