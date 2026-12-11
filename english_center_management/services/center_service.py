from datetime import datetime
import json
import os
import uuid
from typing import Dict, List, Optional, Tuple
from models.admin import Admin
from models.course import Course
from models.schedule import ScheduleSlot
from models.student import Student
from models.teacher import Teacher
from services.conflict_checker import ConflictChecker
from services.quiz_service import Question, QuizService
from utils.csv_helper import CSVHelper


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class CenterRepository:
    """Quản lý trạng thái tập trung và lưu trữ bền vững CSV/JSON cho Web & CLI."""

    def __init__(self, data_dir: Optional[str] = None):
        self.data_dir = data_dir or os.path.join(BASE_DIR, "data")
        self.students_csv = os.path.join(self.data_dir, "students.csv")
        self.users_json = os.path.join(self.data_dir, "users.json")
        self.questions_json = os.path.join(self.data_dir, "questions.json")
        self.schedules_json = os.path.join(self.data_dir, "schedules.json")
        self.notifications_json = os.path.join(self.data_dir, "notifications.json")
        self.courses_json = os.path.join(self.data_dir, "courses.json")
        self.materials_json = os.path.join(self.data_dir, "materials.json")
        self.assignments_json = os.path.join(self.data_dir, "assignments.json")
        self.enroll_requests_json = os.path.join(self.data_dir, "enroll_requests.json")
        self.payroll_json = os.path.join(self.data_dir, "payroll.json")

        self.users_raw: List[Dict] = []
        self.admins: List[Admin] = []
        self.teachers: List[Teacher] = []
        self.students: List[Student] = []
        self.schedules: List[ScheduleSlot] = []
        self.courses: List[Course] = []
        self.courses_meta: Dict[str, Dict] = {}
        self.notification_logs: List[Dict] = []
        self.materials: List[Dict] = []
        self.assignments: List[Dict] = []
        self.enroll_requests: List[Dict] = []
        self.payroll_state: Dict[str, Dict] = {}
        self.quiz_service = QuizService(self.questions_json)

        self.reload()

    def reload(self) -> None:
        """Nạp lại toàn bộ dữ liệu từ CSV và JSON."""
        self.users_raw = self._read_json(self.users_json, [])
        self.admins = []
        self.teachers = []

        for u in self.users_raw:
            role = u.get("role", "").upper()
            if role == "ADMIN":
                self.admins.append(
                    Admin(
                        person_id=u["person_id"],
                        name=u["name"],
                        phone=u["phone"],
                        email=u["email"],
                        admin_code=u["admin_code"],
                        department=u.get("department", "Ban Điều Hành Trung Tâm"),
                    )
                )
            elif role == "TEACHER":
                self.teachers.append(
                    Teacher(
                        person_id=u["person_id"],
                        name=u["name"],
                        phone=u["phone"],
                        email=u["email"],
                        teacher_code=u["teacher_code"],
                        hourly_rate=float(u["hourly_rate"]),
                        teaching_hours=float(u.get("teaching_hours", 0.0)),
                    )
                )

        self.students = CSVHelper.load_students_from_csv(self.students_csv)

        raw_schedules = self._read_json(self.schedules_json, [])
        self.schedules = [
            ScheduleSlot(
                day_of_week=item["day_of_week"],
                start_time=item["start_time"],
                end_time=item["end_time"],
                room=item["room"],
                teacher_code=item["teacher_code"],
                course_id=item.get("course_id", ""),
                mode=item.get("mode", "Offline"),
                meeting_link=item.get("meeting_link", ""),
                slot_id=item.get("slot_id", ""),
                adjusted=item.get("adjusted", False),
                change_note=item.get("change_note", ""),
            )
            for item in raw_schedules
        ]
        self.schedules.sort(key=lambda s: s.sort_key())

        self.notification_logs = self._read_json(self.notifications_json, [])
        for entry in self.notification_logs:
            target_code = entry.get("student_code")
            for st in self.students:
                if not target_code or st.student_code == target_code:
                    st.load_notification(entry)

        self._load_courses()
        self.materials = self._read_json(self.materials_json, self._default_materials())
        self.assignments = self._read_json(self.assignments_json, self._default_assignments())
        self.enroll_requests = self._read_json(self.enroll_requests_json, [])
        self.payroll_state = self._read_json(self.payroll_json, {})

    def _load_courses(self) -> None:
        raw_courses = self._read_json(self.courses_json, None)
        if raw_courses is None:
            student_codes = [s.student_code for s in self.students]
            raw_courses = [
                {
                    "course_id": "IELTS_65",
                    "course_name": "IELTS Intensive 6.5+",
                    "fee": 6500000,
                    "teacher_code": "GV_IELTS",
                    "level": "B2 - C1",
                    "description": "Luyện 4 kỹ năng IELTS chuyên sâu, cam kết đầu ra 6.5+.",
                    "student_codes": student_codes,
                },
                {
                    "course_id": "TOEIC_750",
                    "course_name": "TOEIC Target 750+",
                    "fee": 4200000,
                    "teacher_code": "GV_TOEIC",
                    "level": "B1 - B2",
                    "description": "Chiến lược nghe đọc TOEIC và giải đề thực chiến.",
                    "student_codes": [c for c in student_codes if c != "HV101"],
                },
            ]
            self._write_json(self.courses_json, raw_courses)

        self.courses = []
        self.courses_meta = {}
        student_map = {s.student_code: s for s in self.students}
        for item in raw_courses:
            teacher = self.find_teacher(item.get("teacher_code", ""))
            course = Course(
                course_id=item["course_id"],
                course_name=item["course_name"],
                fee=float(item["fee"]),
                teacher=teacher,
            )
            for code in item.get("student_codes", []):
                st = student_map.get(code)
                if st:
                    course.add_student(st)
            self.courses.append(course)
            self.courses_meta[course.course_id] = item

    @staticmethod
    def _default_materials() -> List[Dict]:
        return [
            {
                "material_id": "MAT01",
                "title": "IELTS Reading Strategies - Skimming & Scanning",
                "description": "Tài liệu hướng dẫn chiến lược đọc hiểu Academic và bộ từ vựng học thuật tuần 1.",
                "filename": "IELTS_Reading_Week1.pdf",
                "course_id": "IELTS_65",
                "teacher_code": "GV_IELTS",
                "uploaded_at": "08/12/2026 19:00",
                "sent_to_class": True,
            },
            {
                "material_id": "MAT02",
                "title": "TOEIC Part 5 Grammar Essentials",
                "description": "Tổng hợp cấu trúc câu điều kiện, thì quá khứ và trạng từ thường gặp.",
                "filename": "TOEIC_Part5_Grammar.pdf",
                "course_id": "TOEIC_750",
                "teacher_code": "GV_TOEIC",
                "uploaded_at": "08/12/2026 18:00",
                "sent_to_class": True,
            },
        ]

    @staticmethod
    def _default_assignments() -> List[Dict]:
        return [
            {
                "assignment_id": "ASM01",
                "title": "Grammar & Vocabulary Checkpoint 01",
                "course_id": "IELTS_65",
                "teacher_code": "GV_IELTS",
                "due_date": "15/12/2026",
                "status": "OPEN",
                "question_indices": [0, 1, 2],
                "submissions": {
                    "HV101": {
                        "score": 9.0,
                        "submitted_at": "08/12/2026 20:15",
                        "correct_count": 3,
                        "total": 3,
                    }
                },
            },
            {
                "assignment_id": "ASM02",
                "title": "Academic Collocations & Word Form Quiz",
                "course_id": "IELTS_65",
                "teacher_code": "GV_IELTS",
                "due_date": "20/12/2026",
                "status": "OPEN",
                "question_indices": [1, 3, 4],
                "submissions": {},
            },
        ]

    @staticmethod
    def _read_json(path: str, default):
        if not os.path.exists(path):
            return default
        with open(path, mode="r", encoding="utf-8") as f:
            return json.load(f)

    @staticmethod
    def _write_json(path: str, payload) -> None:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, mode="w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)

    def save_students(self) -> None:
        CSVHelper.save_students_to_csv(self.students_csv, self.students)

    def save_users(self) -> None:
        self._write_json(self.users_json, self.users_raw)

    def save_teachers(self) -> None:
        teacher_map = {t.teacher_code: t for t in self.teachers}
        for u in self.users_raw:
            if u.get("role", "").upper() == "TEACHER":
                t = teacher_map.get(u.get("teacher_code", ""))
                if t:
                    u["teaching_hours"] = round(t.teaching_hours, 2)
                    u["hourly_rate"] = round(t.hourly_rate, 2)
        self.save_users()

    def save_courses(self) -> None:
        payload = []
        for c in self.courses:
            meta = self.courses_meta.get(c.course_id, {})
            payload.append(
                {
                    "course_id": c.course_id,
                    "course_name": c.course_name,
                    "fee": c.fee,
                    "teacher_code": c.teacher.teacher_code if c.teacher else "",
                    "level": meta.get("level", "B1 - B2"),
                    "description": meta.get("description", ""),
                    "student_codes": [st.student_code for st in c.get_students()],
                }
            )
        self._write_json(self.courses_json, payload)

    def save_schedules(self) -> None:
        self.schedules.sort(key=lambda s: s.sort_key())
        self._write_json(self.schedules_json, [s.to_dict() for s in self.schedules])

    def save_notifications(self) -> None:
        self._write_json(self.notifications_json, self.notification_logs[:120])

    def save_materials(self) -> None:
        self._write_json(self.materials_json, self.materials)

    def save_assignments(self) -> None:
        self._write_json(self.assignments_json, self.assignments)

    def save_enroll_requests(self) -> None:
        self._write_json(self.enroll_requests_json, self.enroll_requests)

    def save_payroll(self) -> None:
        self._write_json(self.payroll_json, self.payroll_state)

    def save_questions(self) -> None:
        payload = [
            {"content": q.content, "options": q.options, "correct_idx": q.correct_idx}
            for q in self.quiz_service.question_bank
        ]
        self._write_json(self.questions_json, payload)

    # ---------------------------------------------------------
    # AUTHENTICATION & USER ACCOUNTS
    # ---------------------------------------------------------
    def authenticate(self, username: str, password: str) -> Optional[Dict]:
        uname = username.strip().lower()
        for u in self.users_raw:
            if (
                u.get("username", "").lower() == uname
                or u.get("email", "").lower() == uname
                or u.get("student_code", "").lower() == uname
            ) and u.get("password") == password:
                if u.get("status", "ACTIVE") == "LOCKED":
                    raise ValueError("Tài khoản đã bị khóa. Vui lòng liên hệ Quản trị viên.")
                return u
        return None

    def get_demo_user(self, role: str) -> Optional[Dict]:
        target_role = role.strip().upper()
        for u in self.users_raw:
            if u.get("role", "").upper() == target_role and u.get("status", "ACTIVE") != "LOCKED":
                return u
        return None

    def find_user_by_student_code(self, student_code: str) -> Optional[Dict]:
        for u in self.users_raw:
            if u.get("role", "").upper() == "STUDENT" and u.get("student_code", "").lower() == student_code.strip().lower():
                return u
        return None

    def find_student(self, student_code: str) -> Optional[Student]:
        for st in self.students:
            if st.student_code.lower() == student_code.strip().lower():
                return st
        return None

    def find_teacher(self, teacher_code: str) -> Optional[Teacher]:
        for t in self.teachers:
            if t.teacher_code.lower() == teacher_code.strip().lower():
                return t
        return None

    def find_course(self, course_id: str) -> Optional[Course]:
        for c in self.courses:
            if c.course_id.lower() == course_id.strip().lower():
                return c
        return None

    def get_courses_for_student(self, student_code: str) -> List[Course]:
        return [
            c for c in self.courses if any(st.student_code == student_code for st in c.get_students())
        ]

    def get_courses_for_teacher(self, teacher_code: str) -> List[Course]:
        return [
            c for c in self.courses if c.teacher and c.teacher.teacher_code == teacher_code
        ]

    def get_students_for_teacher(self, teacher_code: str) -> List[Student]:
        seen = set()
        result: List[Student] = []
        for c in self.get_courses_for_teacher(teacher_code):
            for st in c.get_students():
                if st.student_code not in seen:
                    seen.add(st.student_code)
                    result.append(st)
        return result

    # ---------------------------------------------------------
    # STUDENTS & REGISTRATION
    # ---------------------------------------------------------
    def _next_student_code(self) -> str:
        max_num = 100
        for st in self.students:
            if st.student_code.upper().startswith("HV") and st.student_code[2:].isdigit():
                max_num = max(max_num, int(st.student_code[2:]))
        return f"HV{max_num + 1}"

    def _next_person_id(self, prefix: str = "S") -> str:
        existing_ids = {s.person_id for s in self.students} | {u.get("person_id", "") for u in self.users_raw}
        idx = len(self.students) + 1
        pid = f"{prefix}{idx:03d}"
        while pid in existing_ids:
            idx += 1
            pid = f"{prefix}{idx:03d}"
        return pid

    def add_student(
        self,
        name: str,
        phone: str,
        email: str,
        student_code: str = "",
        course_id: str = "",
        username: str = "",
        password: str = "123456",
        status: str = "MUST_CHANGE_PASSWORD",
    ) -> Tuple[Student, Dict]:
        code = (student_code or self._next_student_code()).strip().upper()
        if self.find_student(code):
            raise ValueError(f"Mã học viên '{code}' đã tồn tại.")

        uname = (username or code.lower()).strip().lower()
        if any(u.get("username", "").lower() == uname for u in self.users_raw):
            uname = f"{code.lower()}_{uuid.uuid4().hex[:3]}"

        person_id = self._next_person_id("S")
        student = Student(
            person_id=person_id,
            name=name,
            phone=phone,
            email=email,
            student_code=code,
            attendance_count=0,
            quiz_scores=[],
        )
        self.students.append(student)
        self.save_students()

        if course_id:
            course = self.find_course(course_id)
            if course:
                course.add_student(student)
                self.save_courses()

        user_record = {
            "username": uname,
            "password": password or "123456",
            "role": "STUDENT",
            "person_id": person_id,
            "name": student.name,
            "phone": student.phone,
            "email": student.email,
            "student_code": code,
            "status": status,
            "xp": 0,
            "avatar_text": "".join(w[0] for w in student.name.split()[:2]).upper() or "HV",
            "notification_prefs": {"schedule": True, "material_quiz": True, "general": True},
        }
        self.users_raw.append(user_record)
        self.save_users()
        return student, user_record

    def register_guest_student(
        self,
        name: str,
        email: str,
        phone: str,
        password: str,
        trial_xp: int = 0,
        desired_course_id: str = "",
    ) -> Tuple[Student, Dict]:
        if any(u.get("email", "").lower() == email.strip().lower() for u in self.users_raw):
            raise ValueError("Email này đã được đăng ký tài khoản.")
        code = self._next_student_code()
        student, user_record = self.add_student(
            name=name,
            phone=phone,
            email=email,
            student_code=code,
            course_id="",
            username=code.lower(),
            password=password,
            status="ACTIVE",
        )
        user_record["xp"] = max(0, int(trial_xp or 0))
        self.save_users()

        if desired_course_id:
            self.create_enroll_request(code, desired_course_id)
        return student, user_record

    def create_enroll_request(self, student_code: str, course_id: str) -> Dict:
        st = self.find_student(student_code)
        course = self.find_course(course_id)
        if not st or not course:
            raise ValueError("Không tìm thấy học viên hoặc khóa học.")

        for req in self.enroll_requests:
            if req["student_code"] == st.student_code and req["status"] == "PENDING":
                req["course_id"] = course.course_id
                self.save_enroll_requests()
                return req

        req = {
            "request_id": f"REQ_{uuid.uuid4().hex[:6].upper()}",
            "student_code": st.student_code,
            "student_name": st.name,
            "course_id": course.course_id,
            "course_name": course.course_name,
            "created_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "status": "PENDING",
        }
        self.enroll_requests.insert(0, req)
        self.save_enroll_requests()
        return req

    def approve_enroll_request(self, request_id: str, course_id: Optional[str] = None) -> Dict:
        for req in self.enroll_requests:
            if req["request_id"] == request_id:
                target_course_id = course_id or req["course_id"]
                st = self.find_student(req["student_code"])
                course = self.find_course(target_course_id)
                if not st or not course:
                    raise ValueError("Học viên hoặc khóa học không tồn tại.")
                course.add_student(st)
                self.save_courses()
                req["status"] = "APPROVED"
                req["course_id"] = course.course_id
                req["course_name"] = course.course_name
                self.save_enroll_requests()
                self.broadcast_course_message(
                    course_id=course.course_id,
                    message=f"Chào mừng {st.name} ({st.student_code}) đã chính thức ghi danh vào lớp {course.course_name}.",
                    msg_type="general",
                    sender_name="Ban Điều Hành",
                    sender_role="ADMIN",
                )
                return req
        raise ValueError("Không tìm thấy yêu cầu xếp lớp.")

    def update_student_profile(
        self,
        student_code: str,
        name: str,
        phone: str,
        email: str,
        avatar_text: str = "",
    ) -> Student:
        st = self.find_student(student_code)
        if not st:
            raise ValueError("Không tìm thấy học viên.")
        st.update_contact(name, phone, email)
        self.save_students()

        user = self.find_user_by_student_code(student_code)
        if user:
            user["name"] = st.name
            user["phone"] = st.phone
            user["email"] = st.email
            if avatar_text.strip():
                user["avatar_text"] = avatar_text.strip()[:3].upper()
            self.save_users()
        return st

    def change_user_password(
        self, username: str, current_password: str, new_password: str, confirm_password: str
    ) -> None:
        if len(new_password) < 3:
            raise ValueError("Mật khẩu mới phải có ít nhất 3 ký tự.")
        if new_password != confirm_password:
            raise ValueError("Xác nhận mật khẩu mới không khớp.")
        for u in self.users_raw:
            if u.get("username") == username:
                if u.get("password") != current_password:
                    raise ValueError("Mật khẩu hiện tại không đúng.")
                u["password"] = new_password
                if u.get("status") == "MUST_CHANGE_PASSWORD":
                    u["status"] = "ACTIVE"
                self.save_users()
                return
        raise ValueError("Không tìm thấy tài khoản.")

    def update_notification_prefs(self, username: str, prefs: Dict[str, bool]) -> None:
        for u in self.users_raw:
            if u.get("username") == username:
                u["notification_prefs"] = prefs
                self.save_users()
                return

    def admin_reset_student_password(self, student_code: str, temp_password: str = "123456") -> str:
        user = self.find_user_by_student_code(student_code)
        if not user:
            raise ValueError("Học viên chưa có tài khoản đăng nhập.")
        user["password"] = temp_password
        user["status"] = "MUST_CHANGE_PASSWORD"
        self.save_users()
        return temp_password

    def admin_toggle_student_lock(self, student_code: str) -> str:
        user = self.find_user_by_student_code(student_code)
        if not user:
            raise ValueError("Học viên chưa có tài khoản đăng nhập.")
        new_status = "LOCKED" if user.get("status", "ACTIVE") != "LOCKED" else "ACTIVE"
        user["status"] = new_status
        self.save_users()
        return new_status

    def admin_drop_student(self, student_code: str) -> None:
        code = student_code.strip().upper()
        st = self.find_student(code)
        if not st:
            raise ValueError(f"Không tìm thấy học viên '{code}'.")
        user = self.find_user_by_student_code(code)
        if user:
            user["status"] = "DROPPED"
        else:
            self.users_raw.append(
                {
                    "username": code.lower(),
                    "password": "",
                    "role": "STUDENT",
                    "name": st.name,
                    "student_code": code,
                    "status": "DROPPED",
                }
            )
        for course in self.courses:
            course._students = [s for s in course._students if s.student_code.upper() != code]
        self.save_users()
        self.save_courses()

    def admin_restore_student(self, student_code: str) -> None:
        code = student_code.strip().upper()
        st = self.find_student(code)
        if not st:
            raise ValueError(f"Không tìm thấy học viên '{code}'.")
        user = self.find_user_by_student_code(code)
        if user:
            user["status"] = "ACTIVE"
        self.save_users()

    def admin_delete_student(self, student_code: str) -> None:
        code = student_code.strip().upper()
        st = self.find_student(code)
        if not st:
            raise ValueError(f"Không tìm thấy học viên '{code}'.")
        for course in self.courses:
            course._students = [s for s in course._students if s.student_code.upper() != code]
        self.students = [s for s in self.students if s.student_code.upper() != code]
        self.users_raw = [u for u in self.users_raw if (u.get("student_code") or "").upper() != code]
        self.enroll_requests = [r for r in self.enroll_requests if (r.get("student_code") or "").upper() != code]
        self.save_students()
        self.save_users()
        self.save_courses()
        self.save_enroll_requests()

    def mark_student_attendance(self, student_code: str) -> Student:
        student = self.find_student(student_code)
        if not student:
            raise ValueError(f"Không tìm thấy học viên '{student_code}'.")
        student.mark_attendance()
        self.save_students()
        return student

    # ---------------------------------------------------------
    # TEACHERS & PAYROLL
    # ---------------------------------------------------------
    def add_teacher(
        self, name: str, phone: str, email: str, teacher_code: str, hourly_rate: float
    ) -> Teacher:
        code = teacher_code.strip().upper()
        if self.find_teacher(code):
            raise ValueError(f"Mã giảng viên '{code}' đã tồn tại.")
        pid = self._next_person_id("T")
        teacher = Teacher(
            person_id=pid,
            name=name,
            phone=phone,
            email=email,
            teacher_code=code,
            hourly_rate=float(hourly_rate),
            teaching_hours=0.0,
        )
        self.teachers.append(teacher)
        self.users_raw.append(
            {
                "username": code.lower(),
                "password": "123",
                "role": "TEACHER",
                "person_id": pid,
                "name": teacher.name,
                "phone": teacher.phone,
                "email": teacher.email,
                "teacher_code": code,
                "hourly_rate": teacher.hourly_rate,
                "teaching_hours": 0.0,
                "status": "ACTIVE",
            }
        )
        self.save_users()
        return teacher

    def log_teacher_hours(self, teacher_code: str, hours: float) -> Teacher:
        teacher = self.find_teacher(teacher_code)
        if not teacher:
            raise ValueError(f"Không tìm thấy giảng viên '{teacher_code}'.")
        teacher.log_hours(hours)
        self.save_teachers()
        return teacher

    def adjust_teacher_hours(
        self, teacher_code: str, new_hours: float, hourly_rate: Optional[float] = None, reason: str = ""
    ) -> Teacher:
        teacher = self.find_teacher(teacher_code)
        if not teacher:
            raise ValueError(f"Không tìm thấy giảng viên '{teacher_code}'.")
        old_hours = teacher.teaching_hours
        teacher.set_teaching_hours(new_hours)
        if hourly_rate is not None:
            teacher.set_hourly_rate(hourly_rate)
        self.save_teachers()

        state = self.payroll_state.setdefault(teacher.teacher_code, {"paid": False, "logs": []})
        state.setdefault("logs", []).insert(
            0,
            {
                "time": datetime.now().strftime("%d/%m %H:%M"),
                "detail": f"{old_hours:.1f}h → {teacher.teaching_hours:.1f}h"
                + (f" ({reason})" if reason else ""),
            },
        )
        self.save_payroll()
        return teacher

    def toggle_teacher_payroll_paid(self, teacher_code: str, period: str = "12/2026") -> bool:
        teacher = self.find_teacher(teacher_code)
        if not teacher:
            raise ValueError("Không tìm thấy giảng viên.")
        state = self.payroll_state.setdefault(teacher.teacher_code, {"paid": False, "period": period, "logs": []})
        state["paid"] = not bool(state.get("paid", False))
        state["period"] = period
        state["paid_at"] = datetime.now().strftime("%d/%m/%Y %H:%M") if state["paid"] else ""
        self.save_payroll()
        return state["paid"]

    # ---------------------------------------------------------
    # OBSERVER & NOTIFICATIONS
    # ---------------------------------------------------------
    def toggle_course_observer(self, course_id: str, student_code: str, subscribe: bool) -> Course:
        course = self.find_course(course_id)
        student = self.find_student(student_code)
        if not course or not student:
            raise ValueError("Không tìm thấy khóa học hoặc học viên.")
        if subscribe:
            course.attach(student)
        else:
            course.detach(student)
        self.save_courses()
        return course

    def broadcast_course_message(
        self,
        course_id: str,
        message: str,
        msg_type: str = "general",
        sender_name: str = "Hệ thống",
        sender_role: str = "TEACHER",
        meta: Optional[Dict] = None,
    ) -> Tuple[Optional[Course], List[Dict]]:
        clean_msg = message.strip()
        if not clean_msg:
            raise ValueError("Nội dung thông báo không được để trống.")

        target_students: List[Student] = []
        course_name = "Toàn trung tâm"
        course = None

        if course_id == "ALL_SYSTEM" or course_id == "ALL_STUDENTS":
            target_students = list(self.students)
            course_name = "Toàn bộ học viên" if course_id == "ALL_STUDENTS" else "Toàn hệ thống"
        elif course_id == "ALL_TEACHERS":
            target_students = []
            course_name = "Toàn bộ giảng viên"
        else:
            course = self.find_course(course_id) or self.courses[0]
            course_name = course.course_name
            if msg_type == "schedule":
                course.announce_schedule_change(clean_msg)
            elif msg_type == "quiz":
                course.announce_new_quiz(clean_msg)
            else:
                course.broadcast_announcement(clean_msg)
            target_students = course.get_students()

        now_str = datetime.now().strftime("%d/%m %H:%M")
        new_entries: List[Dict] = []

        if course_id == "ALL_TEACHERS":
            for t in self.teachers:
                entry = {
                    "notif_id": uuid.uuid4().hex[:8],
                    "time": now_str,
                    "student": f"GV: {t.name} ({t.teacher_code})",
                    "student_code": t.teacher_code,
                    "course_id": course_id,
                    "course_name": course_name,
                    "msg_type": msg_type,
                    "sender_name": sender_name,
                    "sender_role": sender_role,
                    "message": clean_msg,
                    "meta": meta or {},
                    "read": False,
                }
                new_entries.append(entry)
        else:
            for st in target_students:
                if course is None:
                    st.update(f"[{course_name}] {clean_msg}")
                entry = {
                    "notif_id": uuid.uuid4().hex[:8],
                    "time": now_str,
                    "student": f"{st.name} ({st.student_code})",
                    "student_code": st.student_code,
                    "course_id": course.course_id if course else course_id,
                    "course_name": course_name,
                    "msg_type": msg_type,
                    "sender_name": sender_name,
                    "sender_role": sender_role,
                    "message": clean_msg,
                    "meta": meta or {},
                    "read": False,
                }
                new_entries.append(entry)

        self.notification_logs = new_entries + self.notification_logs
        self.save_notifications()
        return course, new_entries

    def mark_notification_read(self, notif_id: str, student_code: Optional[str] = None) -> None:
        for n in self.notification_logs:
            if n.get("notif_id") == notif_id:
                if not student_code or n.get("student_code") == student_code:
                    n["read"] = True
                    self.save_notifications()
                    return

    def clear_notifications(self) -> None:
        self.notification_logs = []
        for st in self.students:
            st._notifications.clear()
        self.save_notifications()

    # ---------------------------------------------------------
    # SCHEDULES
    # ---------------------------------------------------------
    def add_schedule_slot(
        self,
        course_id: str,
        day_of_week: str,
        start_time: str,
        end_time: str,
        room: str,
        teacher_code: str,
        mode: str = "Offline",
        meeting_link: str = "",
    ) -> Tuple[bool, str]:
        new_slot = ScheduleSlot(
            day_of_week=day_of_week,
            start_time=start_time,
            end_time=end_time,
            room=room,
            teacher_code=teacher_code,
            course_id=course_id,
            mode=mode,
            meeting_link=meeting_link,
        )
        ok, reason = ConflictChecker.validate_new_slot(self.schedules, new_slot)
        if not ok:
            return False, reason

        self.schedules.append(new_slot)
        self.save_schedules()
        return True, reason

    def update_schedule_slot(
        self,
        slot_id: str,
        day_of_week: str,
        start_time: str,
        end_time: str,
        room: str,
        teacher_code: Optional[str] = None,
        mode: str = "Offline",
        meeting_link: str = "",
        reason: str = "",
        notify_students: bool = False,
        sender_name: str = "Giảng viên",
    ) -> Tuple[bool, str]:
        target_idx = next((i for i, s in enumerate(self.schedules) if s.slot_id == slot_id), None)
        if target_idx is None:
            return False, "Không tìm thấy ca học cần thay đổi."

        old_slot = self.schedules[target_idx]
        updated_slot = ScheduleSlot(
            day_of_week=day_of_week,
            start_time=start_time,
            end_time=end_time,
            room=room,
            teacher_code=teacher_code or old_slot.teacher_code,
            course_id=old_slot.course_id,
            mode=mode,
            meeting_link=meeting_link,
            slot_id=old_slot.slot_id,
            adjusted=True,
            change_note=reason,
        )
        ok, msg = ConflictChecker.validate_new_slot(
            self.schedules, updated_slot, ignore_slot_id=old_slot.slot_id
        )
        if not ok:
            return False, msg

        self.schedules[target_idx] = updated_slot
        self.save_schedules()

        if notify_students:
            old_desc = f"{old_slot.day_of_week} {old_slot.start_time.strftime('%H:%M')}-{old_slot.end_time.strftime('%H:%M')} ({old_slot.room})"
            new_desc = f"{updated_slot.day_of_week} {updated_slot.start_time.strftime('%H:%M')}-{updated_slot.end_time.strftime('%H:%M')} ({updated_slot.room})"
            self.broadcast_course_message(
                course_id=updated_slot.course_id,
                message=f"Lịch học đổi từ {old_desc} sang {new_desc}." + (f" Lý do: {reason}" if reason else ""),
                msg_type="schedule",
                sender_name=sender_name,
                sender_role="TEACHER",
                meta={
                    "old_slot": old_desc,
                    "new_slot": new_desc,
                    "reason": reason,
                },
            )

        return True, "Đã cập nhật lịch học thành công."

    def delete_schedule_slot(self, slot_id: str) -> bool:
        before = len(self.schedules)
        self.schedules = [s for s in self.schedules if s.slot_id != slot_id]
        if len(self.schedules) < before:
            self.save_schedules()
            return True
        return False

    # ---------------------------------------------------------
    # MATERIALS & ASSIGNMENTS
    # ---------------------------------------------------------
    def add_material(
        self,
        title: str,
        description: str,
        filename: str,
        course_id: str,
        teacher_code: str,
        send_now: bool = False,
        sender_name: str = "Giảng viên",
    ) -> Dict:
        mat = {
            "material_id": f"MAT_{uuid.uuid4().hex[:5].upper()}",
            "title": title.strip(),
            "description": description.strip(),
            "filename": filename.strip(),
            "course_id": course_id,
            "teacher_code": teacher_code,
            "uploaded_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "sent_to_class": bool(send_now),
        }
        self.materials.insert(0, mat)
        self.save_materials()
        if send_now:
            self.send_material_to_class(mat["material_id"], sender_name=sender_name)
        return mat

    def send_material_to_class(self, material_id: str, sender_name: str = "Giảng viên") -> Dict:
        for mat in self.materials:
            if mat["material_id"] == material_id:
                mat["sent_to_class"] = True
                self.save_materials()
                self.broadcast_course_message(
                    course_id=mat["course_id"],
                    message=f"Tài liệu mới: {mat['title']} ({mat['filename']})",
                    msg_type="material",
                    sender_name=sender_name,
                    sender_role="TEACHER",
                    meta={"material_id": mat["material_id"], "filename": mat["filename"]},
                )
                return mat
        raise ValueError("Không tìm thấy tài liệu.")

    def delete_material(self, material_id: str) -> None:
        self.materials = [m for m in self.materials if m["material_id"] != material_id]
        self.save_materials()

    def create_assignment(
        self,
        title: str,
        course_id: str,
        teacher_code: str,
        due_date: str,
        sender_name: str = "Giảng viên",
    ) -> Dict:
        total_q = len(self.quiz_service.question_bank)
        indices = list(range(min(3, total_q)))
        asm = {
            "assignment_id": f"ASM_{uuid.uuid4().hex[:5].upper()}",
            "title": title.strip(),
            "course_id": course_id,
            "teacher_code": teacher_code,
            "due_date": due_date.strip(),
            "status": "OPEN",
            "question_indices": indices,
            "submissions": {},
        }
        self.assignments.insert(0, asm)
        self.save_assignments()
        self.broadcast_course_message(
            course_id=course_id,
            message=f"{asm['title']} (Hạn nộp: {asm['due_date']})",
            msg_type="quiz",
            sender_name=sender_name,
            sender_role="TEACHER",
            meta={"assignment_id": asm["assignment_id"], "due_date": asm["due_date"]},
        )
        return asm

    def toggle_assignment_lock(self, assignment_id: str) -> str:
        for asm in self.assignments:
            if asm["assignment_id"] == assignment_id:
                asm["status"] = "LOCKED" if asm.get("status") == "OPEN" else "OPEN"
                self.save_assignments()
                return asm["status"]
        raise ValueError("Không tìm thấy bài tập.")

    def get_assignment_questions(self, assignment: Dict) -> List[Question]:
        bank = self.quiz_service.question_bank
        indices = assignment.get("question_indices", [])
        picked = [bank[i] for i in indices if 0 <= i < len(bank)]
        return picked or self.quiz_service.generate_quiz(3)

    def submit_assignment(
        self, assignment_id: str, student: Student, user_answers: List[int]
    ) -> Tuple[float, List[Dict]]:
        target = next((a for a in self.assignments if a["assignment_id"] == assignment_id), None)
        if not target:
            raise ValueError("Không tìm thấy bài tập.")
        if target.get("status") == "LOCKED":
            raise ValueError("Bài tập đã bị khóa bởi giảng viên, không thể nộp bài.")

        questions = self.get_assignment_questions(target)
        score = self.quiz_service.grade_answers(student, questions, user_answers)
        self.save_students()

        review = [
            {
                "content": q.content,
                "options": q.options,
                "user_idx": ans,
                "correct_idx": q.correct_idx,
                "is_correct": q.is_correct(ans),
            }
            for q, ans in zip(questions, user_answers)
        ]
        target.setdefault("submissions", {})[student.student_code] = {
            "score": score,
            "submitted_at": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "correct_count": sum(1 for r in review if r["is_correct"]),
            "total": len(review),
        }
        self.save_assignments()
        return score, review

    # ---------------------------------------------------------
    # ADMIN CURRICULUM (COURSES & QUESTION BANK)
    # ---------------------------------------------------------
    def upsert_course(
        self, course_id: str, course_name: str, fee: float, teacher_code: str, description: str = ""
    ) -> Course:
        cid = course_id.strip().upper()
        teacher = self.find_teacher(teacher_code)
        existing = self.find_course(cid)
        if existing:
            existing.course_name = course_name.strip()
            existing.fee = float(fee)
            existing.teacher = teacher
            self.courses_meta.setdefault(cid, {})["description"] = description.strip()
            self.save_courses()
            return existing

        new_course = Course(cid, course_name.strip(), float(fee), teacher)
        self.courses.append(new_course)
        self.courses_meta[cid] = {
            "course_id": cid,
            "course_name": new_course.course_name,
            "fee": new_course.fee,
            "teacher_code": teacher.teacher_code if teacher else "",
            "level": "B1 - C1",
            "description": description.strip(),
            "student_codes": [],
        }
        self.save_courses()
        return new_course

    def add_question(self, content: str, options: List[str], correct_idx: int) -> None:
        if not content.strip() or len(options) < 2:
            raise ValueError("Câu hỏi và các phương án không được để trống.")
        self.quiz_service.question_bank.append(Question(content.strip(), options, int(correct_idx)))
        self.save_questions()

    def delete_question(self, idx: int) -> None:
        if 0 <= idx < len(self.quiz_service.question_bank):
            self.quiz_service.question_bank.pop(idx)
            self.save_questions()
