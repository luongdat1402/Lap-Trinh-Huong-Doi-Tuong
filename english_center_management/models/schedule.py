from datetime import time
from typing import Dict, Tuple


class ScheduleSlot:
    """Đại diện một ca học trong tuần, hỗ trợ kiểm tra xung đột phòng và giảng viên."""

    DAY_ORDER = {
        "monday": 1,
        "tuesday": 2,
        "wednesday": 3,
        "thursday": 4,
        "friday": 5,
        "saturday": 6,
        "sunday": 7,
    }

    def __init__(
        self,
        day_of_week: str,
        start_time: str,
        end_time: str,
        room: str,
        teacher_code: str,
        course_id: str = "",
        mode: str = "Offline",
        meeting_link: str = "",
        slot_id: str = "",
        adjusted: bool = False,
        change_note: str = "",
    ):
        self.slot_id = slot_id.strip() or f"{course_id.strip()}_{day_of_week.strip()}_{start_time.strip()}".replace(":", "")
        self.course_id = course_id.strip()
        self.day_of_week = day_of_week.strip()
        self.start_time = self._parse_time(start_time)
        self.end_time = self._parse_time(end_time)
        self.room = room.strip()
        self.teacher_code = teacher_code.strip()
        self.mode = "Online" if str(mode).strip().lower() == "online" else "Offline"
        self.meeting_link = meeting_link.strip()
        self.adjusted = bool(adjusted)
        self.change_note = change_note.strip()

        if not self.day_of_week or not self.room or not self.teacher_code:
            raise ValueError("Thứ, phòng học và mã giảng viên không được để trống.")
        if self.start_time >= self.end_time:
            raise ValueError("Thời gian bắt đầu phải nhỏ hơn thời gian kết thúc.")

    @staticmethod
    def _parse_time(time_str: str) -> time:
        parts = time_str.strip().split(":")
        if len(parts) != 2:
            raise ValueError(f"Định dạng giờ không hợp lệ: '{time_str}'. Yêu cầu HH:MM.")
        h, m = map(int, parts)
        return time(hour=h, minute=m)

    def sort_key(self) -> Tuple[int, time, time]:
        return (self.DAY_ORDER.get(self.day_of_week.lower(), 99), self.start_time, self.end_time)

    def conflicts_with(self, other: "ScheduleSlot") -> Tuple[bool, str]:
        """Kiểm tra xung đột thời gian với một ca học khác cùng thứ."""
        if self.day_of_week.lower() != other.day_of_week.lower():
            return False, ""

        time_overlap = (self.start_time < other.end_time) and (self.end_time > other.start_time)
        if not time_overlap:
            return False, ""

        time_range = f"{self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')}"
        if (
            self.mode == "Offline"
            and other.mode == "Offline"
            and self.room.lower() == other.room.lower()
        ):
            return True, f"Trùng phòng học '{self.room}' vào {self.day_of_week} ({time_range})"

        if self.teacher_code.lower() == other.teacher_code.lower():
            return True, (
                f"Giảng viên '{self.teacher_code}' bị trùng lịch dạy vào {self.day_of_week} "
                f"({time_range})"
            )

        return False, ""

    def to_dict(self) -> Dict[str, object]:
        """Xuất ca học dạng từ điển để lưu JSON và hiển thị UI."""
        return {
            "slot_id": self.slot_id,
            "course_id": self.course_id,
            "day_of_week": self.day_of_week,
            "start_time": self.start_time.strftime("%H:%M"),
            "end_time": self.end_time.strftime("%H:%M"),
            "room": self.room,
            "teacher_code": self.teacher_code,
            "mode": self.mode,
            "meeting_link": self.meeting_link,
            "adjusted": self.adjusted,
            "change_note": self.change_note,
        }

    def __str__(self) -> str:
        return (
            f"{self.day_of_week} ({self.start_time.strftime('%H:%M')}-{self.end_time.strftime('%H:%M')}) "
            f"| [{self.mode}] Phòng: {self.room} | GV: {self.teacher_code}"
        )
