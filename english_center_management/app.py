from functools import wraps
import os
from typing import Optional
from flask import (
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)
from werkzeug.utils import secure_filename
from services.center_service import CenterRepository
from services.quiz_service import Question


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def create_app(data_dir: Optional[str] = None) -> Flask:
    """Khởi tạo ứng dụng Flask cho Hệ thống Quản lý Trung tâm Tiếng Anh."""
    app = Flask(__name__)
    app.secret_key = os.environ.get("FLASK_SECRET_KEY", "english-center-oop-secret-2026")
    repo = CenterRepository(data_dir=data_dir)
    upload_dir = os.path.join(BASE_DIR, "static", "uploads")
    os.makedirs(upload_dir, exist_ok=True)
    app.config["REPO"] = repo
    app.config["UPLOAD_FOLDER"] = upload_dir

    def login_required(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if "user" not in session:
                return redirect(url_for("login"))
            return fn(*args, **kwargs)

        return wrapper

    def roles_required(*allowed_roles: str):
        def decorator(fn):
            @wraps(fn)
            def wrapper(*args, **kwargs):
                user = session.get("user")
                if not user:
                    return redirect(url_for("login"))
                if user.get("role", "").upper() not in allowed_roles:
                    flash("Bạn không có quyền thực hiện thao tác này.", "danger")
                    return redirect(url_for("dashboard"))
                return fn(*args, **kwargs)

            return wrapper

        return decorator

    def set_session_user(user_dict: dict) -> None:
        session["user"] = {
            "username": user_dict["username"],
            "role": user_dict["role"].upper(),
            "person_id": user_dict["person_id"],
            "name": user_dict["name"],
            "email": user_dict.get("email", ""),
            "phone": user_dict.get("phone", ""),
            "admin_code": user_dict.get("admin_code", ""),
            "department": user_dict.get("department", ""),
            "teacher_code": user_dict.get("teacher_code", ""),
            "student_code": user_dict.get("student_code", ""),
            "avatar_text": user_dict.get("avatar_text", ""),
            "xp": user_dict.get("xp", 0),
        }
        session["role"] = user_dict["role"].upper()

    @app.context_processor
    def inject_globals():
        user = session.get("user")
        role = session.get("role", "GUEST")
        unread_count = 0
        if user and role == "STUDENT":
            sc = user.get("student_code", "")
            unread_count = sum(
                1
                for n in repo.notification_logs
                if n.get("student_code") == sc and not n.get("read", False)
            )
        return {
            "current_user": user,
            "current_role": role,
            "unread_notifications_count": unread_count,
            "all_courses": repo.courses,
        }

    # ---------------------------------------------------------
    # AUTHENTICATION & GUEST HOME
    # ---------------------------------------------------------
    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "")
            password = request.form.get("password", "")
            from_modal = request.form.get("from_modal") == "1"
            try:
                user = repo.authenticate(username, password)
                if user:
                    set_session_user(user)
                    flash(f"Chào mừng {user['name']} đăng nhập hệ thống.", "success")
                    return redirect(url_for("dashboard"))
                err_msg = "Tên đăng nhập hoặc mật khẩu không chính xác."
            except ValueError as exc:
                err_msg = str(exc)

            if from_modal:
                session["login_modal_error"] = err_msg
                session["login_modal_username"] = username
                return redirect(url_for("dashboard"))
            flash(err_msg, "danger")
            return render_template(
                "login.html",
                last_username=username,
            )

        return render_template("login.html", last_username="")

    @app.route("/register", methods=["POST"])
    def register():
        name = request.form.get("name", "")
        email = request.form.get("email", "")
        phone = request.form.get("phone", "")
        password = request.form.get("password", "")
        desired_course_id = request.form.get("desired_course_id", "")
        try:
            trial_xp = int(request.form.get("trial_xp", "0") or 0)
        except ValueError:
            trial_xp = 0

        try:
            st, user_record = repo.register_guest_student(
                name=name,
                email=email,
                phone=phone,
                password=password,
                trial_xp=trial_xp,
                desired_course_id=desired_course_id,
            )
            set_session_user(user_record)
            flash(
                f"Đăng ký thành công! Mã học viên của bạn là {st.student_code}. "
                + (
                    "Yêu cầu xếp lớp đã được gửi tới Quản trị viên."
                    if desired_course_id
                    else "Bạn có thể tự luyện ngay hoặc chọn khóa học để xếp lớp."
                ),
                "success",
            )
            return redirect(url_for("dashboard"))
        except ValueError as exc:
            flash(str(exc), "danger")
            return redirect(url_for("dashboard"))

    @app.route("/login/demo/<role>", methods=["POST"])
    def login_demo(role: str):
        target = role.strip().upper()
        if target == "GUEST":
            session.clear()
            flash("Đã chuyển sang chế độ Khách (Guest).", "success")
            return redirect(url_for("dashboard"))

        user = repo.get_demo_user(target)
        if not user:
            flash("Không tìm thấy tài khoản demo cho vai trò này.", "danger")
            return redirect(url_for("dashboard"))
        set_session_user(user)
        flash(f"Đã chuyển nhanh sang góc nhìn {user['role']} ({user['name']}).", "success")
        return redirect(url_for("dashboard"))

    @app.route("/logout")
    def logout():
        session.clear()
        flash("Bạn đã đăng xuất về chế độ Khách.", "success")
        return redirect(url_for("dashboard"))

    @app.route("/api/support", methods=["POST"])
    def api_support():
        data = request.get_json(silent=True) or request.form
        msg_text = (data.get("message") or "").strip()
        if not msg_text:
            return jsonify({"ok": False, "error": "Tin nhắn trống."}), 400
        user = session.get("user")
        sender = user["name"] if user else "Khách (Guest)"
        repo.notifications.insert(
            0,
            {
                "id": f"SUP_{len(repo.notifications) + 1:04d}",
                "title": f"[Hỗ trợ] Tin nhắn mới từ {sender}",
                "message": msg_text,
                "course_id": "SYSTEM",
                "sender": sender,
                "timestamp": "Vừa xong",
                "unread": True,
            },
        )
        repo.save_all()
        return jsonify({"ok": True})

    # ---------------------------------------------------------
    # HOME: GUEST LANDING OR ROLE DASHBOARD
    # ---------------------------------------------------------
    @app.route("/")
    def dashboard():
        if "user" not in session:
            return render_template(
                "guest_home.html",
                active_page="guest_home",
                courses=repo.courses,
                materials=repo.materials[:3],
                questions=repo.quiz_service.question_bank[:3],
                login_modal_error=session.pop("login_modal_error", None),
                login_modal_username=session.pop("login_modal_username", ""),
            )

        user = session["user"]
        role = user["role"]
        course_names = {c.course_id: c.course_name for c in repo.courses}
        teacher_names = {t.teacher_code: t.name for t in repo.teachers}

        if role == "TEACHER":
            t_code = user.get("teacher_code", "")
            personal_teacher = repo.find_teacher(t_code)
            teacher_courses = repo.get_courses_for_teacher(t_code)
            teacher_students = repo.get_students_for_teacher(t_code)
            visible_schedules = [s for s in repo.schedules if s.teacher_code == t_code]
            all_scores = [sc for s in teacher_students for sc in s.quiz_scores]
            avg_quiz = round(sum(all_scores) / len(all_scores), 2) if all_scores else 0.0
            avg_att = (
                round(sum(s.attendance_count for s in teacher_students) / len(teacher_students), 1)
                if teacher_students
                else 0.0
            )
            return render_template(
                "dashboard.html",
                active_page="dashboard",
                total_students=len(teacher_students),
                avg_attendance=avg_att,
                avg_quiz=avg_quiz,
                total_payroll=personal_teacher.calculate_salary() if personal_teacher else 0.0,
                courses=teacher_courses,
                schedules=visible_schedules,
                personal_teacher=personal_teacher,
                course_names=course_names,
                teacher_names=teacher_names,
            )

        if role == "STUDENT":
            s_code = user.get("student_code", "")
            personal_student = repo.find_student(s_code)
            enrolled_courses = repo.get_courses_for_student(s_code)
            enrolled_ids = {c.course_id for c in enrolled_courses}
            visible_schedules = [s for s in repo.schedules if s.course_id in enrolled_ids]
            user_record = repo.find_user_by_student_code(s_code) or {}
            pending_req = next(
                (r for r in repo.enroll_requests if r["student_code"] == s_code and r["status"] == "PENDING"),
                None,
            )
            return render_template(
                "dashboard.html",
                active_page="dashboard",
                courses=enrolled_courses,
                schedules=visible_schedules,
                personal_student=personal_student,
                student_xp=user_record.get("xp", 0),
                pending_enroll_request=pending_req,
                course_names=course_names,
                teacher_names=teacher_names,
            )

        # ADMIN DASHBOARD
        total_students = len(repo.students)
        expected_revenue = sum(c.fee * len(c.get_students()) for c in repo.courses)
        total_payroll = sum(t.calculate_salary() for t in repo.teachers)
        pending_requests_count = sum(1 for r in repo.enroll_requests if r["status"] == "PENDING")
        return render_template(
            "dashboard.html",
            active_page="dashboard",
            total_students=total_students,
            total_courses=len(repo.courses),
            total_teachers=len(repo.teachers),
            expected_revenue=expected_revenue,
            total_payroll=total_payroll,
            pending_requests_count=pending_requests_count,
            courses=repo.courses,
            schedules=repo.schedules,
            course_names=course_names,
            teacher_names=teacher_names,
        )

    # ---------------------------------------------------------
    # STUDENTS & ENROLLMENT
    # ---------------------------------------------------------
    @app.route("/students")
    @login_required
    def students():
        user = session["user"]
        role = user["role"]
        if role == "STUDENT":
            s_code = user.get("student_code", "")
            st = repo.find_student(s_code)
            enrolled_courses = repo.get_courses_for_student(s_code)
            user_record = repo.find_user_by_student_code(s_code) or {}
            return render_template(
                "students.html",
                active_page="students",
                student=st,
                students=[st] if st else [],
                enrolled_courses=enrolled_courses,
                student_xp=user_record.get("xp", 0),
            )

        if role == "TEACHER":
            t_code = user.get("teacher_code", "")
            visible_students = repo.get_students_for_teacher(t_code)
            return render_template(
                "students.html",
                active_page="students",
                students=visible_students,
                courses=repo.get_courses_for_teacher(t_code),
            )

        # ADMIN
        search_q = request.args.get("q", "").strip().lower()
        all_students = repo.students
        if search_q:
            all_students = [
                s
                for s in all_students
                if search_q in s.name.lower()
                or search_q in s.student_code.lower()
                or search_q in s.email.lower()
            ]
        user_accounts = {
            u.get("student_code", ""): u
            for u in repo.users_raw
            if u.get("role", "").upper() == "STUDENT"
        }
        student_courses = {
            s.student_code: [c.course_name for c in repo.get_courses_for_student(s.student_code)]
            for s in repo.students
        }
        created_account = session.pop("created_student_account", None)
        pending_requests = [r for r in repo.enroll_requests if r["status"] == "PENDING"]
        return render_template(
            "students.html",
            active_page="students",
            students=all_students,
            courses=repo.courses,
            user_accounts=user_accounts,
            student_courses=student_courses,
            created_account=created_account,
            pending_requests=pending_requests,
            search_q=request.args.get("q", ""),
        )

    @app.route("/students/add", methods=["POST"])
    @roles_required("ADMIN")
    def add_student():
        name = request.form.get("name", "")
        phone = request.form.get("phone", "")
        email = request.form.get("email", "")
        student_code = request.form.get("student_code", "")
        course_id = request.form.get("course_id", "")
        username = request.form.get("username", "")
        temp_password = request.form.get("temp_password", "123456").strip() or "123456"

        try:
            st, user_rec = repo.add_student(
                name=name,
                phone=phone,
                email=email,
                student_code=student_code,
                course_id=course_id,
                username=username,
                password=temp_password,
            )
            session["created_student_account"] = {
                "student_code": st.student_code,
                "name": st.name,
                "username": user_rec["username"],
                "password": temp_password,
            }
            flash(f"Đã thêm học viên {st.name} ({st.student_code}) và cấp tài khoản đăng nhập.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("students"))

    @app.route("/students/attend/<student_code>", methods=["POST"])
    @roles_required("TEACHER")
    def attend_student(student_code: str):
        try:
            st = repo.mark_student_attendance(student_code)
            flash(
                f"Đã điểm danh +1 buổi cho {st.name} (Tổng: {st.attendance_count} buổi).",
                "success",
            )
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("students"))

    @app.route("/students/reset-password/<student_code>", methods=["POST"])
    @roles_required("ADMIN")
    def reset_student_password(student_code: str):
        try:
            temp_pw = repo.admin_reset_student_password(student_code)
            flash(f"Đã đặt lại mật khẩu tạm '{temp_pw}' cho học viên {student_code}.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("students"))

    @app.route("/students/toggle-lock/<student_code>", methods=["POST"])
    @roles_required("ADMIN")
    def toggle_student_lock(student_code: str):
        try:
            new_status = repo.admin_toggle_student_lock(student_code)
            label = "Đã khóa" if new_status == "LOCKED" else "Đã mở khóa"
            flash(f"{label} tài khoản học viên {student_code}.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("students"))

    @app.route("/students/drop/<student_code>", methods=["POST"])
    @roles_required("ADMIN")
    def drop_student(student_code: str):
        try:
            repo.admin_drop_student(student_code)
            flash(f"Đã đánh dấu học viên {student_code} nghỉ học và gỡ khỏi lớp hiện tại.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("students"))

    @app.route("/students/restore/<student_code>", methods=["POST"])
    @roles_required("ADMIN")
    def restore_student(student_code: str):
        try:
            repo.admin_restore_student(student_code)
            flash(f"Đã khôi phục tài khoản học viên {student_code} về trạng thái Đang hoạt động.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("students"))

    @app.route("/students/delete/<student_code>", methods=["POST"])
    @roles_required("ADMIN")
    def delete_student(student_code: str):
        try:
            repo.admin_delete_student(student_code)
            flash(f"Đã xóa vĩnh viễn học viên {student_code} khỏi hệ thống.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("students"))

    @app.route("/enroll-request", methods=["POST"])
    @roles_required("STUDENT")
    def request_enrollment():
        s_code = session["user"].get("student_code", "")
        course_id = request.form.get("course_id", "")
        try:
            req = repo.create_enroll_request(s_code, course_id)
            flash(f"Đã gửi yêu cầu xếp lớp {req['course_name']} tới Quản trị viên.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(request.referrer or url_for("schedule"))

    @app.route("/students/approve-enroll/<request_id>", methods=["POST"])
    @roles_required("ADMIN")
    def approve_enrollment(request_id: str):
        course_id = request.form.get("course_id") or None
        try:
            req = repo.approve_enroll_request(request_id, course_id)
            flash(
                f"Đã xếp học viên {req['student_name']} ({req['student_code']}) vào {req['course_name']}.",
                "success",
            )
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("students"))

    # ---------------------------------------------------------
    # TEACHERS & PAYROLL
    # ---------------------------------------------------------
    @app.route("/teachers")
    @roles_required("ADMIN", "TEACHER")
    def teachers():
        user = session["user"]
        period = request.args.get("period", "12/2026")
        status_filter = request.args.get("status", "ALL")

        if user["role"] == "TEACHER":
            t = repo.find_teacher(user.get("teacher_code", ""))
            visible_teachers = [t] if t else []
        else:
            visible_teachers = repo.teachers

        teacher_courses = {
            t.teacher_code: repo.get_courses_for_teacher(t.teacher_code)
            for t in visible_teachers
        }

        if status_filter in ("PAID", "UNPAID"):
            want_paid = status_filter == "PAID"
            visible_teachers = [
                t
                for t in visible_teachers
                if bool(repo.payroll_state.get(t.teacher_code, {}).get("paid", False)) == want_paid
            ]

        return render_template(
            "teachers.html",
            active_page="teachers",
            teachers=visible_teachers,
            teacher_courses=teacher_courses,
            payroll_state=repo.payroll_state,
            period=period,
            status_filter=status_filter,
        )

    @app.route("/teachers/add", methods=["POST"])
    @roles_required("ADMIN")
    def add_teacher():
        try:
            t = repo.add_teacher(
                name=request.form.get("name", ""),
                phone=request.form.get("phone", ""),
                email=request.form.get("email", ""),
                teacher_code=request.form.get("teacher_code", ""),
                hourly_rate=float(request.form.get("hourly_rate", "300000")),
            )
            flash(f"Đã thêm giảng viên {t.name} ({t.teacher_code}).", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("teachers"))

    @app.route("/teachers/log-hours/<teacher_code>", methods=["POST"])
    @roles_required("ADMIN", "TEACHER")
    def log_teacher_hours(teacher_code: str):
        user = session["user"]
        if user["role"] == "TEACHER" and user.get("teacher_code") != teacher_code:
            flash("Giảng viên chỉ có thể chấm công cho tài khoản của mình.", "danger")
            return redirect(url_for("teachers"))

        try:
            hours = float(request.form.get("hours", "0"))
            teacher = repo.log_teacher_hours(teacher_code, hours)
            flash(
                f"Đã cộng {hours:.1f} giờ cho {teacher.name}. "
                f"Lương mới: {teacher.calculate_salary():,.0f} VND.",
                "success",
            )
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("teachers"))

    @app.route("/teachers/adjust-hours/<teacher_code>", methods=["POST"])
    @roles_required("ADMIN", "TEACHER")
    def adjust_teacher_hours(teacher_code: str):
        user = session["user"]
        if user["role"] == "TEACHER" and user.get("teacher_code") != teacher_code:
            flash("Bạn không có quyền điều chỉnh giờ của giảng viên khác.", "danger")
            return redirect(url_for("teachers"))

        try:
            new_hours = float(request.form.get("new_hours", "0"))
            reason = request.form.get("reason", "")
            rate_raw = request.form.get("hourly_rate", "").strip()
            new_rate = float(rate_raw) if (rate_raw and user["role"] == "ADMIN") else None
            t = repo.adjust_teacher_hours(teacher_code, new_hours, hourly_rate=new_rate, reason=reason)
            flash(f"Đã điều chỉnh giờ dạy của {t.name} thành {t.teaching_hours:.1f}h.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("teachers"))

    @app.route("/teachers/toggle-paid/<teacher_code>", methods=["POST"])
    @roles_required("ADMIN")
    def toggle_teacher_paid(teacher_code: str):
        period = request.form.get("period", "12/2026")
        try:
            paid = repo.toggle_teacher_payroll_paid(teacher_code, period)
            flash(
                f"Đã cập nhật kỳ lương {period} ({teacher_code}): "
                + ("Đã thanh toán." if paid else "Chưa chi trả."),
                "success",
            )
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("teachers", period=period))

    # ---------------------------------------------------------
    # NOTIFICATIONS (OBSERVER PATTERN)
    # ---------------------------------------------------------
    @app.route("/notifications")
    @login_required
    def notifications():
        user = session["user"]
        role = user["role"]
        course_filter = request.args.get("course_id", "ALL")
        type_filter = request.args.get("msg_type", "ALL")
        q_filter = request.args.get("q", "").strip().lower()

        if role == "STUDENT":
            s_code = user.get("student_code", "")
            logs = [n for n in repo.notification_logs if n.get("student_code") == s_code]
            courses_scope = repo.get_courses_for_student(s_code)
        elif role == "TEACHER":
            t_code = user.get("teacher_code", "")
            courses_scope = repo.get_courses_for_teacher(t_code)
            allowed_cids = {c.course_id for c in courses_scope}
            logs = [
                n
                for n in repo.notification_logs
                if n.get("course_id") in allowed_cids or n.get("course_id") == "ALL_TEACHERS"
            ]
        else:
            courses_scope = repo.courses
            logs = repo.notification_logs

        if course_filter != "ALL":
            logs = [n for n in logs if n.get("course_id") == course_filter]
        if type_filter != "ALL":
            logs = [n for n in logs if n.get("msg_type") == type_filter]
        if q_filter:
            logs = [
                n
                for n in logs
                if q_filter in n.get("student", "").lower()
                or q_filter in n.get("message", "").lower()
            ]

        return render_template(
            "notifications.html",
            active_page="notifications",
            courses=courses_scope,
            all_students=repo.students,
            logs=logs,
            course_filter=course_filter,
            type_filter=type_filter,
            q_filter=request.args.get("q", ""),
        )

    @app.route("/notifications/send", methods=["POST"])
    @roles_required("ADMIN", "TEACHER")
    def send_notification():
        user = session["user"]
        course_id = request.form.get("course_id", "IELTS_65")
        msg_type = request.form.get("msg_type", "general")
        message = request.form.get("message", "")
        context_info = request.form.get("context_info", "").strip()
        full_message = f"{message.strip()} ({context_info})" if context_info else message.strip()

        try:
            _, new_entries = repo.broadcast_course_message(
                course_id=course_id,
                message=full_message,
                msg_type=msg_type,
                sender_name=user["name"],
                sender_role=user["role"],
            )
            flash(f"Đã phát thông báo tới {len(new_entries)} người nhận.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("notifications"))

    @app.route("/notifications/observer-toggle", methods=["POST"])
    @roles_required("ADMIN", "TEACHER")
    def toggle_observer():
        course_id = request.form.get("course_id", "")
        student_code = request.form.get("student_code", "")
        subscribe = request.form.get("action") == "subscribe"
        try:
            course = repo.toggle_course_observer(course_id, student_code, subscribe)
            flash(
                f"Đã {'đăng ký (attach)' if subscribe else 'hủy đăng ký (detach)'} "
                f"{student_code} vào {course.course_name}.",
                "success",
            )
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("notifications"))

    @app.route("/notifications/read/<notif_id>", methods=["POST"])
    @login_required
    def read_notification(notif_id: str):
        s_code = session["user"].get("student_code") if session["role"] == "STUDENT" else None
        repo.mark_notification_read(notif_id, student_code=s_code)
        return redirect(request.referrer or url_for("notifications"))

    @app.route("/notifications/clear", methods=["POST"])
    @roles_required("ADMIN", "TEACHER")
    def clear_notifications():
        repo.clear_notifications()
        flash("Đã làm sạch nhật ký thông báo.", "success")
        return redirect(url_for("notifications"))

    # ---------------------------------------------------------
    # TEACHER: MATERIALS & ASSIGNMENTS
    # ---------------------------------------------------------
    @app.route("/materials")
    @roles_required("TEACHER")
    def materials():
        t_code = session["user"].get("teacher_code", "")
        teacher_courses = repo.get_courses_for_teacher(t_code)
        allowed_cids = {c.course_id for c in teacher_courses}
        teacher_materials = [m for m in repo.materials if m.get("course_id") in allowed_cids]
        teacher_assignments = [a for a in repo.assignments if a.get("course_id") in allowed_cids]
        teacher_students = repo.get_students_for_teacher(t_code)
        course_names = {c.course_id: c.course_name for c in repo.courses}
        tab = request.args.get("tab", "materials")

        return render_template(
            "materials.html",
            active_page="materials",
            tab=tab,
            courses=teacher_courses,
            materials=teacher_materials,
            assignments=teacher_assignments,
            students=teacher_students,
            course_names=course_names,
        )

    @app.route("/materials/upload", methods=["POST"])
    @roles_required("TEACHER")
    def upload_material():
        user = session["user"]
        title = request.form.get("title", "")
        description = request.form.get("description", "")
        course_id = request.form.get("course_id", "")
        send_now = request.form.get("send_now") == "1"
        file_obj = request.files.get("file")

        filename = ""
        if file_obj and file_obj.filename:
            safe_name = secure_filename(file_obj.filename) or "document.pdf"
            file_obj.save(os.path.join(app.config["UPLOAD_FOLDER"], safe_name))
            filename = safe_name
        else:
            filename = request.form.get("filename_fallback", "Lecture_Notes.pdf").strip()

        if not title.strip():
            flash("Vui lòng nhập tiêu đề tài liệu.", "danger")
            return redirect(url_for("materials"))

        repo.add_material(
            title=title,
            description=description,
            filename=filename,
            course_id=course_id,
            teacher_code=user.get("teacher_code", ""),
            send_now=send_now,
            sender_name=user["name"],
        )
        flash("Đã lưu tài liệu vào kho" + (" và gửi tới lớp học." if send_now else "."), "success")
        return redirect(url_for("materials", tab="materials"))

    @app.route("/materials/send/<material_id>", methods=["POST"])
    @roles_required("TEACHER")
    def send_material(material_id: str):
        try:
            mat = repo.send_material_to_class(material_id, sender_name=session["user"]["name"])
            flash(f"Đã phát tài liệu '{mat['title']}' tới toàn bộ học viên lớp.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("materials", tab="materials"))

    @app.route("/materials/delete/<material_id>", methods=["POST"])
    @roles_required("TEACHER")
    def delete_material(material_id: str):
        repo.delete_material(material_id)
        flash("Đã xóa tài liệu khỏi kho.", "success")
        return redirect(url_for("materials", tab="materials"))

    @app.route("/materials/download/<path:filename>")
    @login_required
    def download_material(filename: str):
        safe = secure_filename(filename)
        full_path = os.path.join(app.config["UPLOAD_FOLDER"], safe)
        if os.path.exists(full_path):
            return send_from_directory(app.config["UPLOAD_FOLDER"], safe, as_attachment=True)
        flash(f"Tài liệu mẫu '{filename}' đã sẵn sàng xem trực tuyến.", "success")
        return redirect(request.referrer or url_for("notifications"))

    @app.route("/assignments/create", methods=["POST"])
    @roles_required("TEACHER")
    def create_assignment():
        user = session["user"]
        title = request.form.get("title", "")
        course_id = request.form.get("course_id", "")
        due_date = request.form.get("due_date", "")
        if not title.strip() or not due_date.strip():
            flash("Vui lòng nhập tên bài tập và hạn nộp.", "danger")
            return redirect(url_for("materials", tab="assignments"))

        repo.create_assignment(
            title=title,
            course_id=course_id,
            teacher_code=user.get("teacher_code", ""),
            due_date=due_date,
            sender_name=user["name"],
        )
        flash("Đã giao bài tập mới và gửi thông báo tới học viên.", "success")
        return redirect(url_for("materials", tab="assignments"))

    @app.route("/assignments/toggle-lock/<assignment_id>", methods=["POST"])
    @roles_required("TEACHER")
    def toggle_assignment_lock(assignment_id: str):
        try:
            new_status = repo.toggle_assignment_lock(assignment_id)
            flash(
                "Đã khóa bài tập (ngừng nhận bài nộp)." if new_status == "LOCKED" else "Đã mở lại bài tập.",
                "success",
            )
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("materials", tab="assignments"))

    # ---------------------------------------------------------
    # SCHEDULE & CONFLICT CHECKER
    # ---------------------------------------------------------
    @app.route("/schedule")
    @login_required
    def schedule():
        user = session["user"]
        role = user["role"]
        pending_req = None

        if role == "TEACHER":
            visible_slots = [s for s in repo.schedules if s.teacher_code == user.get("teacher_code")]
        elif role == "STUDENT":
            s_code = user.get("student_code", "")
            enrolled_ids = {c.course_id for c in repo.get_courses_for_student(s_code)}
            visible_slots = [s for s in repo.schedules if s.course_id in enrolled_ids]
            pending_req = next(
                (r for r in repo.enroll_requests if r["student_code"] == s_code and r["status"] == "PENDING"),
                None,
            )
        else:
            visible_slots = repo.schedules

        course_names = {c.course_id: c.course_name for c in repo.courses}
        teacher_names = {t.teacher_code: t.name for t in repo.teachers}

        return render_template(
            "schedule.html",
            active_page="schedule",
            slots=visible_slots,
            courses=repo.courses,
            teachers=repo.teachers,
            course_names=course_names,
            teacher_names=teacher_names,
            pending_enroll_request=pending_req,
        )

    @app.route("/schedule/add", methods=["POST"])
    @roles_required("ADMIN")
    def add_schedule():
        try:
            ok, msg = repo.add_schedule_slot(
                course_id=request.form.get("course_id", "IELTS_65"),
                day_of_week=request.form.get("day_of_week", ""),
                start_time=request.form.get("start_time", ""),
                end_time=request.form.get("end_time", ""),
                room=request.form.get("room", ""),
                teacher_code=request.form.get("teacher_code", ""),
                mode=request.form.get("mode", "Offline"),
                meeting_link=request.form.get("meeting_link", ""),
            )
            flash(msg, "success" if ok else "danger")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("schedule"))

    @app.route("/schedule/update/<slot_id>", methods=["POST"])
    @roles_required("ADMIN", "TEACHER")
    def update_schedule(slot_id: str):
        user = session["user"]
        is_teacher = user["role"] == "TEACHER"
        try:
            ok, msg = repo.update_schedule_slot(
                slot_id=slot_id,
                day_of_week=request.form.get("day_of_week", ""),
                start_time=request.form.get("start_time", ""),
                end_time=request.form.get("end_time", ""),
                room=request.form.get("room", ""),
                teacher_code=request.form.get("teacher_code") if not is_teacher else None,
                mode=request.form.get("mode", "Offline"),
                meeting_link=request.form.get("meeting_link", ""),
                reason=request.form.get("reason", ""),
                notify_students=is_teacher,
                sender_name=user["name"],
            )
            flash(
                msg + (" Đã đồng bộ thông báo tới học viên." if (ok and is_teacher) else ""),
                "success" if ok else "danger",
            )
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("schedule"))

    @app.route("/schedule/delete/<slot_id>", methods=["POST"])
    @roles_required("ADMIN")
    def delete_schedule(slot_id: str):
        if repo.delete_schedule_slot(slot_id):
            flash("Đã xóa ca học khỏi thời khóa biểu.", "success")
        else:
            flash("Không tìm thấy ca học.", "danger")
        return redirect(url_for("schedule"))

    # ---------------------------------------------------------
    # STUDENT QUIZ & PRACTICE (FLASHSTUDY LAYOUT)
    # ---------------------------------------------------------
    @app.route("/quiz")
    @login_required
    def quiz():
        user = session["user"]
        if user["role"] == "ADMIN":
            return redirect(url_for("admin_curriculum"))
        if user["role"] == "TEACHER":
            return redirect(url_for("materials"))

        s_code = user.get("student_code", "")
        tab = request.args.get("tab", "assigned")
        assignment_id = request.args.get("assignment_id", "")

        enrolled_cids = {c.course_id for c in repo.get_courses_for_student(s_code)}
        assigned_list = [a for a in repo.assignments if a.get("course_id") in enrolled_cids]
        course_names = {c.course_id: c.course_name for c in repo.courses}

        active_assignment = None
        questions_payload = []

        if assignment_id:
            active_assignment = next(
                (a for a in assigned_list if a["assignment_id"] == assignment_id), None
            )
            if active_assignment and active_assignment.get("status") != "LOCKED":
                qs = repo.get_assignment_questions(active_assignment)
                questions_payload = [
                    {"content": q.content, "options": q.options, "correct_idx": q.correct_idx}
                    for q in qs
                ]
                session["active_quiz"] = questions_payload
                session["active_assignment_id"] = active_assignment["assignment_id"]
        elif tab == "practice":
            qs = repo.quiz_service.generate_quiz(3)
            questions_payload = [
                {"content": q.content, "options": q.options, "correct_idx": q.correct_idx}
                for q in qs
            ]
            session["active_quiz"] = questions_payload
            session.pop("active_assignment_id", None)

        quiz_result = session.pop("last_quiz_result", None)
        return render_template(
            "quiz.html",
            active_page="quiz",
            tab=tab,
            assigned_list=assigned_list,
            active_assignment=active_assignment,
            questions=questions_payload,
            student_code=s_code,
            course_names=course_names,
            quiz_result=quiz_result,
        )

    @app.route("/quiz/submit", methods=["POST"])
    @login_required
    def submit_quiz():
        raw_questions = session.get("active_quiz")
        if not raw_questions:
            flash("Phiên làm bài đã hết hạn, vui lòng chọn bài hoặc tạo đề mới.", "danger")
            return redirect(url_for("quiz"))

        user = session["user"]
        student_code = (
            user.get("student_code")
            if user["role"] == "STUDENT"
            else request.form.get("student_code", "HV101")
        )
        student = repo.find_student(student_code)
        if not student:
            flash("Không tìm thấy học viên để ghi nhận điểm.", "danger")
            return redirect(url_for("quiz"))

        assignment_id = request.form.get("assignment_id") or session.pop("active_assignment_id", None)
        user_answers = []
        for idx in range(len(raw_questions)):
            val = request.form.get(f"q_{idx}", "-1")
            try:
                user_answers.append(int(val))
            except ValueError:
                user_answers.append(-1)

        try:
            if assignment_id:
                score, review = repo.submit_assignment(assignment_id, student, user_answers)
            else:
                questions = [
                    Question(q["content"], q["options"], int(q["correct_idx"]))
                    for q in raw_questions
                ]
                score = repo.quiz_service.grade_answers(student, questions, user_answers)
                repo.save_students()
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
        except ValueError as exc:
            flash(str(exc), "danger")
            return redirect(url_for("quiz"))

        session["last_quiz_result"] = {
            "student_name": student.name,
            "student_code": student.student_code,
            "score": score,
            "correct_count": sum(1 for r in review if r["is_correct"]),
            "total": len(review),
            "review": review,
        }
        flash(f"Đã chấm điểm tự động: {score:.2f}/10.", "success")
        return redirect(url_for("quiz", tab="practice" if not assignment_id else "assigned"))

    # ---------------------------------------------------------
    # STUDENT SETTINGS
    # ---------------------------------------------------------
    @app.route("/settings")
    @roles_required("STUDENT")
    def settings():
        s_code = session["user"].get("student_code", "")
        st = repo.find_student(s_code)
        user_rec = repo.find_user_by_student_code(s_code) or {}
        enrolled_courses = repo.get_courses_for_student(s_code)
        return render_template(
            "settings.html",
            active_page="settings",
            student=st,
            user_rec=user_rec,
            enrolled_courses=enrolled_courses,
        )

    @app.route("/settings/profile", methods=["POST"])
    @roles_required("STUDENT")
    def update_profile_settings():
        s_code = session["user"].get("student_code", "")
        try:
            st = repo.update_student_profile(
                student_code=s_code,
                name=request.form.get("name", ""),
                phone=request.form.get("phone", ""),
                email=request.form.get("email", ""),
                avatar_text=request.form.get("avatar_text", ""),
            )
            session["user"]["name"] = st.name
            session["user"]["phone"] = st.phone
            session["user"]["email"] = st.email
            if request.form.get("avatar_text", "").strip():
                session["user"]["avatar_text"] = request.form.get("avatar_text", "").strip()[:3].upper()
            session.modified = True
            flash("Đã cập nhật thông tin cá nhân và đồng bộ toàn hệ thống.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("settings"))

    @app.route("/settings/password", methods=["POST"])
    @roles_required("STUDENT")
    def update_password_settings():
        username = session["user"]["username"]
        try:
            repo.change_user_password(
                username=username,
                current_password=request.form.get("current_password", ""),
                new_password=request.form.get("new_password", ""),
                confirm_password=request.form.get("confirm_password", ""),
            )
            flash("Đổi mật khẩu thành công.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("settings"))

    @app.route("/settings/prefs", methods=["POST"])
    @roles_required("STUDENT")
    def update_prefs_settings():
        prefs = {
            "schedule": request.form.get("pref_schedule") == "1",
            "material_quiz": request.form.get("pref_material_quiz") == "1",
            "general": request.form.get("pref_general") == "1",
        }
        repo.update_notification_prefs(session["user"]["username"], prefs)
        flash("Đã lưu tùy chọn thông báo.", "success")
        return redirect(url_for("settings"))

    # ---------------------------------------------------------
    # ADMIN: CURRICULUM & QUESTION BANK
    # ---------------------------------------------------------
    @app.route("/admin/curriculum")
    @roles_required("ADMIN")
    def admin_curriculum():
        return render_template(
            "curriculum.html",
            active_page="curriculum",
            courses=repo.courses,
            courses_meta=repo.courses_meta,
            teachers=repo.teachers,
            questions=repo.quiz_service.question_bank,
        )

    @app.route("/admin/courses/save", methods=["POST"])
    @roles_required("ADMIN")
    def admin_save_course():
        try:
            c = repo.upsert_course(
                course_id=request.form.get("course_id", ""),
                course_name=request.form.get("course_name", ""),
                fee=float(request.form.get("fee", "0")),
                teacher_code=request.form.get("teacher_code", ""),
                description=request.form.get("description", ""),
            )
            flash(f"Đã lưu khóa học {c.course_name} ({c.course_id}).", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("admin_curriculum"))

    @app.route("/admin/questions/add", methods=["POST"])
    @roles_required("ADMIN")
    def admin_add_question():
        content = request.form.get("content", "")
        options = [
            request.form.get("opt_0", "").strip(),
            request.form.get("opt_1", "").strip(),
            request.form.get("opt_2", "").strip(),
            request.form.get("opt_3", "").strip(),
        ]
        try:
            correct_idx = int(request.form.get("correct_idx", "0"))
            repo.add_question(content, [o for o in options if o], correct_idx)
            flash("Đã thêm câu hỏi mới vào ngân hàng đề.", "success")
        except ValueError as exc:
            flash(str(exc), "danger")
        return redirect(url_for("admin_curriculum"))

    @app.route("/admin/questions/delete/<int:idx>", methods=["POST"])
    @roles_required("ADMIN")
    def admin_delete_question(idx: int):
        repo.delete_question(idx)
        flash("Đã xóa câu hỏi khỏi ngân hàng đề.", "success")
        return redirect(url_for("admin_curriculum"))

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
