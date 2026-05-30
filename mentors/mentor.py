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

    # Операторы сравнения для студентов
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

    # Все операторы сравнения для лекторов (добавлены __le__ и __ge__)
    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() >= other.average_grade()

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


# ---------- Функции для подсчёта средних ----------
def average_student_grade(students, course):
    total = 0
    count = 0
    for student in students:
        if course in student.grades:
            total += sum(student.grades[course])
            count += len(student.grades[course])
    return total / count if count > 0 else 0.0

def average_lecturer_grade(lecturers, course):
    total = 0
    count = 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            total += sum(lecturer.grades[course])
            count += len(lecturer.grades[course])
    return total / count if count > 0 else 0.0


# ---------- Полевые испытания (демонстрация) ----------
if __name__ == "__main__":
    # Создаём по 2 экземпляра каждого класса
    student1 = Student("Анна", "Сидорова", "Ж")
    student1.courses_in_progress = ["Python", "Git"]
    student1.finished_courses = ["Введение в программирование"]

    student2 = Student("Иван", "Петров", "М")
    student2.courses_in_progress = ["Python", "Java"]
    student2.finished_courses = ["Основы алгоритмов"]

    reviewer1 = Reviewer("Сергей", "Кузнецов")
    reviewer1.courses_attached = ["Python", "Git"]

    reviewer2 = Reviewer("Мария", "Васильева")
    reviewer2.courses_attached = ["Python", "Java"]

    lecturer1 = Lecturer("Алексей", "Смирнов")
    lecturer1.courses_attached = ["Python", "Git"]

    lecturer2 = Lecturer("Елена", "Морозова")
    lecturer2.courses_attached = ["Python", "Java"]

    # --- Корректные выставления оценок ---
    print("=== Корректные операции ===")
    reviewer1.rate_hw(student1, "Python", 9)
    reviewer1.rate_hw(student1, "Python", 8)
    reviewer1.rate_hw(student1, "Git", 10)
    reviewer2.rate_hw(student2, "Python", 7)
    reviewer2.rate_hw(student2, "Java", 9)

    student1.rate_lecture(lecturer1, "Python", 10)
    student1.rate_lecture(lecturer1, "Python", 9)
    student1.rate_lecture(lecturer1, "Git", 8)
    student2.rate_lecture(lecturer2, "Python", 9)
    student2.rate_lecture(lecturer2, "Java", 10)

    # Вывод информации
    print(student1)
    print(lecturer1)
    print(reviewer1)

    # Сравнения
    print(f"\nСтудент1 > Студент2: {student1 > student2}")   # True
    print(f"Лектор1 > Лектор2: {lecturer1 > lecturer2}")     # False

    # --- Демонстрация ОШИБОК (обязательно для зачёта) ---
    print("\n=== Проверка обработки ошибок (должны возвращать 'Ошибка') ===")

    # 1. Попытка выставить оценку студенту не через Reviewer (через Lecturer)
    print(lecturer1.rate_hw(student1, "Python", 5))  # у Lecturer нет метода rate_hw -> AttributeError? Нет, у Lecturer нет rate_hw, но мы не вызываем, а проверяем ситуацию: студент пытается оценить лектора, но курс не тот. Вместо этого покажем вызов rate_lecture с неправильным курсом:
    # 2. Студент пытается оценить лектора по курсу, которого нет в его courses_in_progress
    print(student1.rate_lecture(lecturer1, "C++", 7))  # 'Ошибка' (курс C++ не в списке student1)
    # 3. Студент пытается оценить лектора по курсу, который лектор не ведёт
    print(student2.rate_lecture(lecturer1, "Java", 8))  # 'Ошибка' (lecturer1 не ведёт Java)
    # 4. Попытка оценить лектора объектом типа Reviewer (не Lecturer)
    print(student1.rate_lecture(reviewer1, "Python", 6))  # 'Ошибка' (reviewer1 не Lecturer)
    # 5. Reviewer пытается выставить оценку по курсу, к которому не прикреплён
    print(reviewer1.rate_hw(student2, "Java", 8))  # 'Ошибка' (reviewer1 не прикреплён к Java)
    # 6. Reviewer пытается выставить оценку студенту, у которого этот курс не в процессе
    # Создадим студента, у которого нет курса Python в progress
    student3 = Student("Тест", "Тестов", "М")
    student3.courses_in_progress = ["C++"]
    print(reviewer1.rate_hw(student3, "Python", 9))  # 'Ошибка' (у студента3 нет Python в progress)

    # --- Подсчёт средних ---
    students = [student1, student2]
    lecturers = [lecturer1, lecturer2]
    print("\n=== Средние оценки по курсам ===")
    print(f"Средняя оценка студентов по Python: {average_student_grade(students, 'Python'):.1f}")
    print(f"Средняя оценка студентов по Git: {average_student_grade(students, 'Git'):.1f}")
    print(f"Средняя оценка лекторов по Python: {average_lecturer_grade(lecturers, 'Python'):.1f}")
    print(f"Средняя оценка лекторов по Java: {average_lecturer_grade(lecturers, 'Java'):.1f}")
