from models.person import Person
from services.center_service import CenterRepository


def print_header(title: str) -> None:
    print("\n" + "=" * 68)
    print(f"  {title}")
    print("=" * 68)


def demo_polymorphism(repo: CenterRepository) -> None:
    print_header("MINH HỌA TÍNH ĐA HÌNH (Person.display_info())")
    people: list[Person] = [*repo.admins, *repo.teachers, *repo.students]
    for person in people:
        person.display_info()


def run_cli() -> None:
    repo = CenterRepository()

    while True:
        print_header("HỆ THỐNG QUẢN LÝ TRUNG TÂM TIẾNG ANH (CONSOLE CLI)")
        print("1. Xem danh sách nhân sự & học viên (Đa hình display_info)")
        print("2. Điểm danh học viên (+1 buổi & lưu CSV)")
        print("3. Chấm công giảng viên & tính lương (vượt 40h thưởng +10%)")
        print("4. Phát thông báo lớp học (Observer Pattern)")
        print("5. Thêm ca học & Kiểm tra xung đột lịch học")
        print("6. Thi trắc nghiệm ngẫu nhiên & Chấm điểm tự động")
        print("0. Thoát")

        choice = input("\nChọn chức năng (0-6): ").strip()

        if choice == "1":
            demo_polymorphism(repo)
        elif choice == "2":
            code = input("Nhập mã học viên (vd: HV101): ").strip()
            try:
                st = repo.mark_student_attendance(code)
                print(f"✅ Đã điểm danh {st.name}. Tổng chuyên cần: {st.attendance_count} buổi.")
            except ValueError as exc:
                print(f"❌ {exc}")
        elif choice == "3":
            code = input("Nhập mã giảng viên (vd: GV_IELTS): ").strip()
            try:
                hours = float(input("Nhập số giờ đứng lớp cần cộng: ").strip())
                t = repo.log_teacher_hours(code, hours)
                t.display_info()
            except ValueError as exc:
                print(f"❌ {exc}")
        elif choice == "4":
            course_id = input("Mã khóa học (IELTS_65 / TOEIC_750): ").strip() or "IELTS_65"
            msg = input("Nội dung thông báo: ").strip()
            try:
                _, entries = repo.broadcast_course_message(course_id, msg)
                print(f"✅ Đã phát thông báo tới {len(entries)} học viên.")
            except ValueError as exc:
                print(f"❌ {exc}")
        elif choice == "5":
            print("\nDanh sách lịch học hiện tại:")
            for slot in repo.schedules:
                print(" -", slot)
            course_id = input("Mã khóa học (IELTS_65 / TOEIC_750): ").strip() or "IELTS_65"
            day = input("Thứ (vd: Monday): ").strip()
            start = input("Giờ bắt đầu (HH:MM, vd: 19:00): ").strip()
            end = input("Giờ kết thúc (HH:MM, vd: 20:30): ").strip()
            room = input("Phòng học (vd: Room_201): ").strip()
            teacher_code = input("Mã giảng viên (vd: GV_IELTS): ").strip()
            try:
                ok, reason = repo.add_schedule_slot(course_id, day, start, end, room, teacher_code)
                print(("✅ " if ok else "⚠️ XUNG ĐỘT: ") + reason)
            except ValueError as exc:
                print(f"❌ {exc}")
        elif choice == "6":
            code = input("Nhập mã học viên dự thi (vd: HV101): ").strip()
            st = repo.find_student(code)
            if not st:
                print("❌ Không tìm thấy học viên.")
                continue
            questions = repo.quiz_service.generate_quiz(3)
            answers = []
            for idx, q in enumerate(questions, start=1):
                print(f"\nCâu {idx}: {q.content}")
                for opt_i, opt in enumerate(q.options):
                    print(f"  {opt_i}. {opt}")
                try:
                    ans = int(input("Đáp án của bạn (0-3): ").strip())
                except ValueError:
                    ans = -1
                answers.append(ans)
            score = repo.quiz_service.grade_answers(st, questions, answers)
            repo.save_students()
            print(f"\n🎯 Điểm của {st.name}: {score:.2f}/10 (Đã lưu vào CSV).")
        elif choice == "0":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")


if __name__ == "__main__":
    run_cli()
