class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lector)
                and course in lecturer.courses_attached
                and course in self.courses_in_progress):
            lecturer.grades.setdefault(course, []).append(grade)
            return None
        else:
            return 'Ошибка'

    def _avg_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self._avg_grade():.1f}\n"
                f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
                f"Завершенные курсы: {', '.join(self.finished_courses)}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return False
        return self._avg_grade() < other._avg_grade()


class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []


class Lector(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student)
                and course in self.courses_attached
                and course in student.courses_in_progress):
            student.grades.setdefault(course, []).append(grade)
            return None
        else:
            return 'Ошибка'

    def _avg_grade(self):
        all_grades = [g for grades in self.grades.values() for g in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {self._avg_grade():.1f}")

    def __lt__(self, other):
        if not isinstance(other, Lector):
            return False
        return self._avg_grade() < other._avg_grade()


class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if (isinstance(student, Student)
                and course in self.courses_attached
                and course in student.courses_in_progress):
            student.grades.setdefault(course, []).append(grade)
            return None
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"


# ==== ФУНКЦИИ ПОЛЕВЫХ ИСПЫТАНИЙ ====

def avg_students_grade_by_course(students_list, course_name):
    total = []
    for student in students_list:
        total += student.grades.get(course_name, [])
    return sum(total) / len(total) if total else 0


def avg_lectors_grade_by_course(lectors_list, course_name):
    total = []
    for lector in lectors_list:
        total += lector.grades.get(course_name, [])
    return sum(total) / len(total) if total else 0


# ==== ПОЛЕВЫЕ ИСПЫТАНИЯ ====

student_1 = Student('Ruoy', 'Eman', 'm')
student_2 = Student('Anna', 'Ivanova', 'f')

lector_1 = Lector('Some', 'Buddy')
lector_2 = Lector('Ivan', 'Petrov')

reviewer_1 = Reviewer('Petr', 'Sidorov')
reviewer_2 = Reviewer('Olga', 'Smirnova')

student_1.courses_in_progress += ['Python', 'Git']
student_1.finished_courses += ['Введение в программирование']
student_2.courses_in_progress += ['Python', 'Java']
student_2.finished_courses += ['Основы ООП']

lector_1.courses_attached += ['Python', 'Git']
lector_2.courses_attached += ['Python', 'Java']

reviewer_1.courses_attached += ['Python']
reviewer_2.courses_attached += ['Git', 'Java']

# Проверка всех методов
reviewer_1.rate_hw(student_1, 'Python', 10)
reviewer_1.rate_hw(student_2, 'Python', 9)
reviewer_2.rate_hw(student_1, 'Git', 8)
reviewer_2.rate_hw(student_2, 'Java', 9)

lector_1.rate_hw(student_1, 'Python', 9)
lector_1.rate_hw(student_2, 'Python', 8)
lector_2.rate_hw(student_2, 'Java', 10)

student_1.rate_lecture(lector_1, 'Python', 10)
student_1.rate_lecture(lector_1, 'Git', 9)
student_2.rate_lecture(lector_1, 'Python', 8)
student_2.rate_lecture(lector_2, 'Java', 9)

print("=== Студенты ===")
print(student_1); print()
print(student_2); print()

print("=== Лекторы ===")
print(lector_1); print()
print(lector_2); print()

print("=== Ревьюеры ===")
print(reviewer_1); print()
print(reviewer_2); print()

print("student_1 < student_2:", student_1 < student_2)
print("lector_1 > lector_2:", lector_1 > lector_2)
print()

students = [student_1, student_2]
lectors = [lector_1, lector_2]

for c in ['Python', 'Git', 'Java']:
    print(f"Средняя оценка студентов по курсу {c}:",
          avg_students_grade_by_course(students, c))
    print(f"Средняя оценка лекторов по курсу {c}:",
          avg_lectors_grade_by_course(lectors, c))