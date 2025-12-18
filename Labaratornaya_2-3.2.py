class Engine:
    def __init__(self, power=0):
        self.__power = power

    @property
    def power(self):
        return self.__power

    @power.setter
    def power(self, value):
        self.__power = value

class Passenger:
    def __init__(self, name=""):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

class Car:
    def __init__(self, model="", engine=None):
        self._model = model
        self._engine = engine if engine else Engine()
        self._passenger1 = None
        self._passenger2 = None

    def add_passenger(self, passenger):
        if self._passenger1 is None:
            self._passenger1 = passenger
            print(f"Пассажир {passenger.name} сел на место 1.")
        elif self._passenger2 is None:
            self._passenger2 = passenger
            print(f"Пассажир {passenger.name} сел на место 2.")
        else:
            print("Места в автомобиле закончились!")

    def remove_passenger(self, passenger):
        if self._passenger1 == passenger:
            self._passenger1 = None
            print(f"Пассажир {passenger.name} вышел из места 1.")
        elif self._passenger2 == passenger:
            self._passenger2 = None
            print(f"Пассажир {passenger.name} вышел из места 2.")
        else:
            print(f"Пассажир {passenger.name} не найден в автомобиле.")

    def display_info(self):
        print(f"\n--- Информация об автомобиле ---")
        print(f"Модель: {self._model}")
        print(f"Мощность двигателя: {self._engine.power} л.с.")
        print("Пассажиры:")
        if self._passenger1:
            print(f"  Место 1: {self._passenger1.name}")
        else:
            print("  Место 1: свободно")
        if self._passenger2:
            print(f"  Место 2: {self._passenger2.name}")
        else:
            print("  Место 2: свободно")


def main():
    engine = Engine(200)
    car = Car("Dodge Challenger", engine)

    p1 = Passenger("Александр")
    p2 = Passenger("Альберт")
    p3 = Passenger("Наруто")

    car.add_passenger(p1)
    car.add_passenger(p2)
    car.add_passenger(p3)

    car.display_info()
    car.remove_passenger(p1)

    car.display_info()
    car.remove_passenger(p3)

if __name__ == "__main__":
    main()