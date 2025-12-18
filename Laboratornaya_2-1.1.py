class Dog:
    def __init__(self, name="", breed="", age=0):
        self._name = name
        self._breed = breed
        self._age = age

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def breed(self):
        return self._breed

    @breed.setter
    def breed(self, value):
        self._breed = value

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            print("Ошибка: возраст не может быть отрицательным")
            return
        self._age = value

    def display_info(self):
        print(f"Имя: {self.name}, Порода: {self.breed}, Возраст: {self.age}")


def main():
    dogs = []
    n = int(input("Сколько собак вы хотите добавить? "))

    for i in range(n):
        print(f"\nВведите данные для собаки №{i + 1}:")
        name = input("Имя: ")
        breed = input("Порода: ")
        age = input("Возраст: ")

        dog = Dog(name, breed, age)
        dogs.append(dog)

    print("\nСписок всех собак:")
    for dog in dogs:
        dog.display_info()

if __name__ == "__main__":
    main()