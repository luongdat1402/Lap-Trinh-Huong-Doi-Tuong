import csv
import os
from typing import List
from models.student import Student


class CSVHelper:
    """Tiện ích đọc và ghi toàn bộ thông tin học viên ra file CSV."""

    FIELDNAMES = [
        "person_id",
        "name",
        "phone",
        "email",
        "student_code",
        "attendance_count",
        "quiz_scores",
    ]

    @staticmethod
    def load_students_from_csv(file_path: str) -> List[Student]:
        students: List[Student] = []
        if not os.path.exists(file_path):
            return students

        with open(file_path, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                scores_raw = row.get("quiz_scores", "").strip()
                scores = (
                    [float(x) for x in scores_raw.split(";") if x.strip()]
                    if scores_raw
                    else []
                )
                attendance = int(row.get("attendance_count", 0) or 0)

                st = Student(
                    person_id=row["person_id"].strip(),
                    name=row["name"].strip(),
                    phone=row["phone"].strip(),
                    email=row["email"].strip(),
                    student_code=row["student_code"].strip(),
                    attendance_count=attendance,
                    quiz_scores=scores,
                )
                students.append(st)
        return students

    @staticmethod
    def save_students_to_csv(file_path: str, students: List[Student]) -> None:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=CSVHelper.FIELDNAMES)
            writer.writeheader()
            for st in students:
                scores_str = ";".join(f"{s:.2f}" for s in st.quiz_scores)
                writer.writerow(
                    {
                        "person_id": st.person_id,
                        "name": st.name,
                        "phone": st.phone,
                        "email": st.email,
                        "student_code": st.student_code,
                        "attendance_count": st.attendance_count,
                        "quiz_scores": scores_str,
                    }
                )
