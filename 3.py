class Reviewer:
    """Класс проверяющего (ревьюера)"""

    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name

    def __str__(self):
        return (f"Имя: {self.first_name}\n"
                f"Фамилия: {self.last_name}")


class Lecturer:
    """Класс лектора"""

    def __init__(self, first_name, last_name, avg_lecture_score):
        self.first_name = first_name
        self.last_name = last_name
        self.avg_lecture_score = avg_lecture_score

    def __str__(self):
        return (f"Имя: {self.first_name}\n"
                f"Фамилия: {self.last_name}\n"
                f"Средняя оценка за лекции: {self.avg_lecture_score}")

    # Сравнение лекторов по средней оценке за лекции
    def __eq__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_lecture_score == other.avg_lecture_score
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_lecture_score < other.avg_lecture_score
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_lecture_score > other.avg_lecture_score
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_lecture_score <= other.avg_lecture_score
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Lecturer):
            return self.avg_lecture_score >= other.avg_lecture_score
        return NotImplemented


class Student:
    """Класс студента"""

    def __init__(self, first_name, last_name, avg_homework_score,
                 courses_in_progress, completed_courses):
        self.first_name = first_name
        self.last_name = last_name
        self.avg_homework_score = avg_homework_score
        self.courses_in_progress = courses_in_progress
        self.completed_courses = completed_courses

    def __str__(self):
        courses_in_progress = ", ".join(self.courses_in_progress)
        completed_courses = ", ".join(self.completed_courses)
        return (f"Имя: {self.first_name}\n"
                f"Фамилия: {self.last_name}\n"
                f"Средняя оценка за домашние задания: {self.avg_homework_score}\n"
                f"Курсы в процессе изучения: {courses_in_progress}\n"
                f"Завершенные курсы: {completed_courses}")

    # Сравнение студентов по средней оценке за домашние задания
    def __eq__(self, other):
        if isinstance(other, Student):
            return self.avg_homework_score == other.avg_homework_score
        return NotImplemented

    def __lt__(self, other):
        if isinstance(other, Student):
            return self.avg_homework_score < other.avg_homework_score
        return NotImplemented

    def __gt__(self, other):
        if isinstance(other, Student):
            return self.avg_homework_score > other.avg_homework_score
        return NotImplemented

    def __le__(self, other):
        if isinstance(other, Student):
            return self.avg_homework_score <= other.avg_homework_score
        return NotImplemented

    def __ge__(self, other):
        if isinstance(other, Student):
            return self.avg_homework_score >= other.avg_homework_score
        return NotImplemented