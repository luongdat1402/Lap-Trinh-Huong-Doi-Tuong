from typing import List, Optional, Tuple
from models.schedule import ScheduleSlot


class ConflictChecker:
    """Thuật toán kiểm tra xung đột lịch học theo khoảng thời gian [S, E], thứ, phòng và giảng viên."""

    @staticmethod
    def validate_new_slot(
        existing_slots: List[ScheduleSlot],
        new_slot: ScheduleSlot,
        ignore_slot_id: Optional[str] = None,
    ) -> Tuple[bool, str]:
        for slot in existing_slots:
            if ignore_slot_id and slot.slot_id == ignore_slot_id:
                continue
            is_conflict, reason = slot.conflicts_with(new_slot)
            if is_conflict:
                return False, reason
        return True, "Hợp lệ, không có xung đột lịch học."
