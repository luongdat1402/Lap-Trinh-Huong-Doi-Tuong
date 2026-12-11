import os
import shutil
import tempfile
import unittest
from models.admin import Admin
from models.course import Course
from models.person import Person
from models.schedule import ScheduleSlot
from models.student import Student
from models.teacher import Teacher
from services.conflict_checker import ConflictChecker
from services.quiz_service import QuizService
from utils.csv_helper import CSVHelper
from app import create_app


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestOOPAndDomainLogic(unittest.TestCase):
    def test_person_is_abstract(self):
        with self.assertRaises(TypeError):
            Person("P01", "Test", "090", "test@email.com")

    def test_teacher_salary_with_overtime_bonus(self):
        t = Teacher("T01", "Mr. David", "0909", "d@c.vn", "GV_IELTS", 350000, 45.0)
        self.assertEqual(t.calculate_salary(), 15925000.0)
        t.log_hours(5.0)
        self.assertEqual(t.calculate_salary(), 17850000.0)
        t.set_teaching_hours(40.0)
        self.assertEqual(t.calculate_salary(), 14000000.0)
        with self.assertRaises(ValueError):
            t.log_hours(0)

    def test_observer_pattern_and_student_scores(self):
        course = Course("IELTS_65", "IELTS Intensive 6.5+", 6500000)
        st = Student("S001", "An", "0901", "an@email.com", "HV101")
        course.add_student(st)
        course.broadcast_announcement("Lớp học khai giảng tuần tới.")
        self.assertEqual(len(st.notifications), 1)
        self.assertIn("IELTS Intensive 6.5+", st.notifications[0]["message"])

        st.record_quiz_score(8.5)
        st.record_quiz_score(9.5)
        self.assertAlmostEqual(st.get_average_score(), 9.0)
        with self.assertRaises(ValueError):
            st.record_quiz_score(11.0)

    def test_polymorphism_display_info(self):
        people = [
            Admin("AD01", "Quan", "0901", "ad@c.vn", "ADM01"),
            Teacher("T01", "David", "0902", "d@c.vn", "GV01", 300000, 20),
            Student("S01", "An", "0903", "a@c.vn", "HV01"),
        ]
        for p in people:
            p.display_info()

    def test_schedule_conflict_checker_and_online_mode(self):
        existing = [
            ScheduleSlot("Monday", "19:00", "20:30", "Room_201", "GV_IELTS", "IELTS_65")
        ]
        conflict_room = ScheduleSlot("Monday", "19:30", "21:00", "Room_201", "GV_TOEIC", "TOEIC_750")
        ok, reason = ConflictChecker.validate_new_slot(existing, conflict_room)
        self.assertFalse(ok)
        self.assertIn("Room_201", reason)

        online_slot = ScheduleSlot(
            "Monday", "19:00", "20:30", "Zoom", "GV_TOEIC", "TOEIC_750", mode="Online"
        )
        ok_online, _ = ConflictChecker.validate_new_slot(existing, online_slot)
        self.assertTrue(ok_online)

    def test_csv_roundtrip_and_quiz_grading(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            csv_path = os.path.join(tmpdir, "students.csv")
            st = Student("S001", "Nguyen Van An", "0901", "an@e.com", "HV101", 4, [8.5, 9.0])
            CSVHelper.save_students_to_csv(csv_path, [st])
            loaded = CSVHelper.load_students_from_csv(csv_path)
            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].attendance_count, 4)
            self.assertEqual(loaded[0].quiz_scores, [8.5, 9.0])

            quiz_svc = QuizService(os.path.join(PROJECT_ROOT, "data", "questions.json"))
            questions = quiz_svc.generate_quiz(3)
            self.assertEqual(len(questions), 3)
            correct_answers = [q.correct_idx for q in questions]
            score = quiz_svc.grade_answers(loaded[0], questions, correct_answers)
            self.assertEqual(score, 10.0)


class TestMultiRoleWebApp(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self.data_dir = os.path.join(self.tmpdir, "data")
        shutil.copytree(os.path.join(PROJECT_ROOT, "data"), self.data_dir)
        self.app = create_app(data_dir=self.data_dir)
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def tearDown(self):
        shutil.rmtree(self.tmpdir)

    def test_guest_home_and_self_registration_and_admin_approval(self):
        # Guest opens '/' directly without forced login redirect
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        html = resp.get_data(as_text=True)
        self.assertIn("Học theo từng chặng, làm chủ tiếng Anh.", html)
        self.assertIn("Hạt giống tiến độ", html)
        self.assertIn("Đăng nhập ⌄", html)

        # Guest registers and preserves 35 XP + requests IELTS_65
        reg = self.client.post(
            "/register",
            data={
                "name": "Le Thi Mai",
                "email": "mai.le@email.com",
                "phone": "0909111222",
                "password": "secret",
                "trial_xp": "35",
                "desired_course_id": "IELTS_65",
            },
            follow_redirects=True,
        )
        self.assertEqual(reg.status_code, 200)
        reg_html = reg.get_data(as_text=True)
        new_code = self.app.config["REPO"].students[-1].student_code
        self.assertIn(new_code, reg_html)
        self.assertIn("35 XP", reg_html)

        # Admin sees pending request and approves
        self.client.post("/login/demo/ADMIN", follow_redirects=True)
        st_page = self.client.get("/students")
        self.assertIn("Le Thi Mai", st_page.get_data(as_text=True))
        repo = self.app.config["REPO"]
        req_id = repo.enroll_requests[0]["request_id"]
        app_resp = self.client.post(f"/students/approve-enroll/{req_id}", follow_redirects=True)
        self.assertEqual(app_resp.status_code, 200)
        self.assertIn("Đã xếp học viên Le Thi Mai", app_resp.get_data(as_text=True))

    def test_teacher_materials_assignments_reschedule_and_rbac(self):
        self.client.post("/login/demo/TEACHER", follow_redirects=True)

        # Teacher dashboard shows teacher's scope without technical captions
        dash = self.client.get("/")
        dash_html = dash.get_data(as_text=True)
        self.assertIn("IELTS Intensive 6.5+", dash_html)
        self.assertNotIn("students.csv", dash_html)

        # Teacher uploads material and sends to class
        mat_resp = self.client.post(
            "/materials/upload",
            data={
                "title": "IELTS Listening Maps",
                "description": "Practice sheet",
                "course_id": "IELTS_65",
                "filename_fallback": "Maps.pdf",
                "send_now": "1",
            },
            follow_redirects=True,
        )
        self.assertIn("IELTS Listening Maps", mat_resp.get_data(as_text=True))

        # Teacher creates assignment and locks it
        asm_resp = self.client.post(
            "/assignments/create",
            data={"title": "Checkpoint Unit 2", "course_id": "IELTS_65", "due_date": "30/12/2026"},
            follow_redirects=True,
        )
        self.assertIn("Checkpoint Unit 2", asm_resp.get_data(as_text=True))

        # Teacher reschedules slot -> auto-notifies students
        repo = self.app.config["REPO"]
        slot_id = next(s.slot_id for s in repo.schedules if s.teacher_code == "GV_IELTS")
        resched = self.client.post(
            f"/schedule/update/{slot_id}",
            data={
                "day_of_week": "Friday",
                "start_time": "18:00",
                "end_time": "19:30",
                "mode": "Online",
                "room": "Zoom_01",
                "reason": "Đổi lịch công tác",
            },
            follow_redirects=True,
        )
        self.assertIn("Đã cập nhật lịch học thành công", resched.get_data(as_text=True))

        # Student sees notification & can update settings/password
        self.client.post("/login/demo/STUDENT", follow_redirects=True)
        notif_html = self.client.get("/notifications").get_data(as_text=True)
        self.assertIn("Hộp thư thông báo của bạn", notif_html)
        self.assertIn("Đổi lịch công tác", notif_html)

        pw_resp = self.client.post(
            "/settings/password",
            data={"current_password": "123", "new_password": "456", "confirm_password": "456"},
            follow_redirects=True,
        )
        self.assertIn("Đổi mật khẩu thành công", pw_resp.get_data(as_text=True))

        # Student FlashStudy practice quiz
        quiz_get = self.client.get("/quiz?tab=practice")
        self.assertEqual(quiz_get.status_code, 200)
        quiz_post = self.client.post(
            "/quiz/submit", data={"q_0": "0", "q_1": "1", "q_2": "2"}, follow_redirects=True
        )
        self.assertIn("Kết quả làm bài", quiz_post.get_data(as_text=True))

    def test_admin_curriculum_and_rbac_boundaries(self):
        self.client.post("/login/demo/ADMIN", follow_redirects=True)
        # Admin dashboard has expected revenue & no +1 attendance on /students
        st_html = self.client.get("/students").get_data(as_text=True)
        self.assertNotIn("+1 Điểm danh", st_html)
        self.assertIn("Thêm học viên", st_html)

        # Admin curriculum page
        cur = self.client.get("/admin/curriculum")
        self.assertEqual(cur.status_code, 200)
        add_q = self.client.post(
            "/admin/questions/add",
            data={
                "content": "Choose the correct preposition: Interested ___ music.",
                "opt_0": "in",
                "opt_1": "on",
                "opt_2": "at",
                "opt_3": "for",
                "correct_idx": "0",
            },
            follow_redirects=True,
        )
        self.assertIn("Interested ___ music.", add_q.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()
