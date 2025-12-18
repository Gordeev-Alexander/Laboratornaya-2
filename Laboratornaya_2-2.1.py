from datetime import datetime, date

class Student:
    def __init__(self, name="", birth_date=None, group="", student_id=0, average_score=0.0):
        self._name = name
        self._birth_date = birth_date
        self._group = group
        self._student_id = student_id
        self._average_score = average_score

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def birth_date(self):
        return self._birth_date

    @birth_date.setter
    def birth_date(self, value):
        self._birth_date = value

    @property
    def group(self):
        return self._group

    @group.setter
    def group(self, value):
        self._group = value

    @property
    def student_id(self):
        return self._student_id

    @student_id.setter
    def student_id(self, value):
        self._student_id = value

    @property
    def average_score(self):
        return self._average_score

    @average_score.setter
    def average_score(self, value):
        self._average_score = value

    def get_age(self):
        if self._birth_date is None:
            return 0
        today = date.today()
        born = self._birth_date
        if isinstance(born, datetime):
            born = born.date()
        age = today.year - born.year
        if (today.month, today.day) < (born.month, born.day):
            age -= 1
        return age

    def to_string(self):
        return (
            f"Студент: {self._name}\n"
            f"Дата рождения: {self._birth_date.strftime('%d.%m.%Y') if self._birth_date else 'не указана'}\n"
            f"Группа: {self._group}\n"
            f"ID: {self._student_id}\n"
            f"Средний балл: {self._average_score:.2f}\n"
            f"Возраст: {self.get_age()} лет\n"
            f"{'Отличник!' if self.is_excellent_student() else 'Не отличник'}"
        )

    def is_excellent_student(self):
        return self._average_score >= 4.8


if __name__ == "__main__":
    student1 = Student(
        name="Гордеев Александр Витальевич",
        birth_date=datetime(2003, 9, 30),
        group="24ИБ1б",
        student_id=1001,
        average_score=4.8
    )

    student2 = Student(
        name="Альберт Эйнштейн",
        birth_date=datetime(1879, 3, 14),
        group="24ИБ1б",
        student_id=1002,
        average_score=5.0
    )

    student3 = Student(
        name="Наруто Узумаки",
        birth_date=datetime(2005, 5, 20),
        group="24ИБ1б",
        student_id=1003,
        average_score=3.6
    )

    print("=== Студент 1 ===")
    print(student1.to_string())
    print("\n=== Студент 2 ===")
    print(student2.to_string())
    print("\n=== Студент 3 ===")
    print(student3.to_string())