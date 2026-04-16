

class Question:
    def __init__(self, text, options, correct):
        self.text = text
        self.options = options
        self.correct = correct


class Exam:
    def __init__(self, title):
        self.title = title
        self.questions = []

    def add_question(self, q):
        self.questions.append(q)


class ExamSession:
    def __init__(self, exam, student_id):
        self.exam = exam
        self.student_id = student_id
        self.answers = {}
        self.score = 0

    def answer(self, q_index, option):
        self.answers[q_index] = option

    def submit(self):
        score = 0
        for i, q in enumerate(self.exam.questions):
            if i in self.answers and self.answers[i] == q.correct:
                score += 1
        self.score = score
        return score
