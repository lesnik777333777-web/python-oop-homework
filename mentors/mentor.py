class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if isinstance(lecturer, Lecturer) and course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course].append(grade)
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def average_grade(self):
        total = 0
        count = 0
        for grades_list in self.grades.values():
            total += sum(grades_list)
            count += len(grades_list)
        return total / count if count > 0 else 0.0

    def __str__(self):
        avg = self.average_grade()
        courses_in_progress_str = ", ".join(self.courses_in_progress)
        finished_courses_str = ", ".join(self.finished_courses)
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {avg:.1f}\n"
                f"Курсы в процессе изучения: {courses_in_progress_str}\n"
                f"Завершенные курсы: {finished_courses_str}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() >= other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()

class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        total = 0
        count = 0
        for grades_list in self.grades.values():
            total += sum(grades_list)
            count += len(grades_list)
        return total / count if count > 0 else 0.0

    def __str__(self):
        avg = self.average_grade()
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {avg:.1f}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()

class Reviewer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course].append(grade)
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

# ---------- Функции для задания №4 ----------
def average_student_grade(students, course):
    """Принимает список студентов и название курса.
    Возвращает среднюю оценку за домашние задания по этому курсу."""
    total = 0
    count = 0
    for student in students:
        if course in student.grades:
            total += sum(student.grades[course])
            count += len(student.grades[course])
    return total / count if count > 0 else 0.0

def average_lecturer_grade(lecturers, course):
    """Принимает список лекторов и название курса.
    Возвращает среднюю оценку за лекции по этому курсу."""
    total = 0
    count = 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            total += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    return total / count if count > 0 else 0.0

# ---------- Полевые испытания ----------
if __name__ == "__main__":
    # Создаём 2 экземпляра Student
    student1 = Student("Анна", "Сидорова", "Ж")
    student1.courses_in_progress = ["Python", "Git"]
    student1.finished_courses = ["Введение в программирование"]

    student2 = Student("Иван", "Петров", "М")
    student2.courses_in_progress = ["Python", "Java"]
    student2.finished_courses = ["Основы алгоритмов"]

    # Создаём 2 экземпляра Reviewer
    reviewer1 = Reviewer("Сергей", "Кузнецов")
    reviewer1.courses_attached = ["Python", "Git"]

    reviewer2 = Reviewer("Мария", "Васильева")
    reviewer2.courses_attached = ["Python", "Java"]

    # Создаём 2 экземпляра Lecturer
    lecturer1 = Lecturer("Алексей", "Смирнов")
    lecturer1.courses_attached = ["Python", "Git"]

    lecturer2 = Lecturer("Елена", "Морозова")
    lecturer2.courses_attached = ["Python", "Java"]

    # Проверяем метод rate_hw у Reviewer
    reviewer1.rate_hw(student1, "Python", 9)
    reviewer1.rate_hw(student1, "Python", 8)
    reviewer1.rate_hw(student1, "Git", 10)
    reviewer2.rate_hw(student2, "Python", 7)
    reviewer2.rate_hw(student2, "Java", 9)

    # Проверяем метод rate_lecture у Student
    student1.rate_lecture(lecturer1, "Python", 10)
    student1.rate_lecture(lecturer1, "Python", 9)
    student1.rate_lecture(lecturer1, "Git", 8)
    student2.rate_lecture(lecturer2, "Python", 9)
    student2.rate_lecture(lecturer2, "Java", 10)

    # Проверяем __str__
    print("=== Вывод студента ===")
    print(student1)
    print("\n=== Вывод лектора ===")
    print(lecturer1)
    print("\n=== Вывод ревьюера ===")
    print(reviewer1)

    # Проверяем сравнение
    print("\n=== Сравнение ===")
    print(f"Студент1 > Студент2: {student1 > student2}")  # False, т.к. средняя у student1 (9.0) > (8.0)? Уточним: student1: (9+8+10)/3=9, student2: (7+9)/2=8 -> True
    print(f"Лектор1 > Лектор2: {lecturer1 > lecturer2}")  # (10+9+8)/3=9, (9+10)/2=9.5 -> False

    # Проверяем функции подсчёта средних по курсу
    students = [student1, student2]
    lecturers = [lecturer1, lecturer2]

    print("\n=== Средние оценки по курсам ===")
    print(f"Средняя оценка студентов по Python: {average_student_grade(students, 'Python'):.1f}")
    # Студент1: 9,8 (средняя 8.5), Студент2: 7 → (8.5+7)/2? Нет, функция суммирует все оценки: (9+8+7)/3=8.0
    print(f"Средняя оценка студентов по Git: {average_student_grade(students, 'Git'):.1f}")  # только студент1: (10)/1=10
    print(f"Средняя оценка лекторов по Python: {average_lecturer_grade(lecturers, 'Python'):.1f}")  # лектор1: 10,9 (средняя 9.5), лектор2: 9 → (9.5+9)/2=9.25 -> 9.3
    print(f"Средняя оценка лекторов по Java: {average_lecturer_grade(lecturers, 'Java'):.1f}")     # только лектор2: 10 -> 10.0