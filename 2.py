class Lecturer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.grades = {}              # {курс: [оценки за лекции]}
        self.courses_attached = []

    def __str__(self):
        return f'{self.name} {self.surname}'


class Reviewer:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def rate_hw(self, student_obj, course, grade):
        """Выставление оценки студенту за ДЗ по курсу."""
        if (isinstance(student_obj, Student)
                and course in self.courses_attached
                and course in student_obj.courses_in_progress):
            student_obj.grades.setdefault(course, []).append(grade)
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        return f'{self.name} {self.surname}'


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}              # {курс: [оценки за ДЗ]}

    def rate_lecture(self, lecturer_obj, course, grade):
        """Выставление оценки лектору за лекции по курсу."""
        if not isinstance(lecturer_obj, Lecturer):
            return 'Ошибка'
        if not isinstance(grade, int) or isinstance(grade, bool) or not (0 <= grade <= 10):
            return 'Ошибка'
        if (course in self.courses_in_progress
                and course in lecturer_obj.courses_attached):
            lecturer_obj.grades.setdefault(course, []).append(grade)
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        return f'{self.name} {self.surname}'


# --- Проверка из условия ---
def main():
    lecturer = Lecturer('Иван', 'Иванов')
    reviewer = Reviewer('Пётр', 'Петров')
    student = Student('Алёхина', 'Ольга', 'Ж')

    student.courses_in_progress += ['Python', 'Java']
    lecturer.courses_attached += ['Python', 'C++']
    reviewer.courses_attached += ['Python', 'C++']

    print(student.rate_lecture(lecturer, 'Python', 7))   # None
    print(student.rate_lecture(lecturer, 'Java', 8))     # Ошибка
    print(student.rate_lecture(lecturer, 'С++', 8))      # Ошибка  (кириллическая С)
    print(student.rate_lecture(reviewer, 'Python', 6))   # Ошибка

    print(lecturer.grades)  # {'Python': [7]}


if __name__ == '__main__':
    main()