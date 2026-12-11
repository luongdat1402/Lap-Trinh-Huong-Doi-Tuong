import json
import os
import random
from typing import List
from models.student import Student


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_QUESTIONS_FILE = os.path.join(BASE_DIR, "data", "questions.json")


class Question:
    """Lớp câu hỏi trắc nghiệm tiếng Anh."""

    def __init__(self, content: str, options: List[str], correct_idx: int):
        self.content = content
        self.options = options
        self.correct_idx = correct_idx

    def is_correct(self, user_answer_idx: int) -> bool:
        return user_answer_idx == self.correct_idx


class QuizService:
    """Dịch vụ nạp ngân hàng câu hỏi JSON, sinh đề ngẫu nhiên và chấm điểm tự động."""

    def __init__(self, questions_file: str = DEFAULT_QUESTIONS_FILE):
        self.questions_file = questions_file
        self.question_bank: List[Question] = self._load_questions()

    def _load_questions(self) -> List[Question]:
        if os.path.exists(self.questions_file):
            with open(self.questions_file, mode="r", encoding="utf-8") as f:
                raw_data = json.load(f)
                return [
                    Question(item["content"], item["options"], int(item["correct_idx"]))
                    for item in raw_data
                ]
        return [
            Question(
                "Choose the correct form: She _____ to the cinema yesterday.",
                ["go", "goes", "went", "gone"],
                2,
            ),
            Question(
                "Identify the synonym of 'Significant':",
                ["Trivial", "Important", "Minute", "Ordinary"],
                1,
            ),
            Question(
                "Fill in the blank: If I _____ you, I would take that course.",
                ["am", "was", "were", "be"],
                2,
            ),
        ]

    def generate_quiz(self, num_questions: int = 3) -> List[Question]:
        count = min(num_questions, len(self.question_bank))
        return random.sample(self.question_bank, count)

    def grade_answers(
        self, student: Student, questions: List[Question], user_answers: List[int]
    ) -> float:
        """Chấm điểm tự động thang 10 và lưu kết quả vào đối tượng Student."""
        correct_count = sum(
            1 for q, ans in zip(questions, user_answers) if q.is_correct(ans)
        )
        final_score = round((correct_count / len(questions)) * 10.0, 2) if questions else 0.0
        student.record_quiz_score(final_score)
        return final_score
