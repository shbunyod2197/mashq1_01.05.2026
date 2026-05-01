# 1
class Transport:
    def __init__(self, speed, fuel):
        self.speed = speed
        self.fuel = fuel

    def move(self):
        print(f"Transport{self.speed} - tezligi, {self.fuel} yoqilg'i bilan harakatlanmoqda")


class Car(Transport):
    def __init__(self, brand, speed, fuel, color):
        super().__init__(speed, fuel)
        self.brand = brand
        self.color = color

    def move(self):
        super().move()
        print(f"Car {self.brand} - rang {self.color}")

m1 = Car("cobold", "150", 30, "oq")
m1.move()


# 2
class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def introduce(self):
        print(self.name, self.age, self.gender)

class Student(Person):
    def __init__(self, name, age, gender, grade, university):
        super().__init__(name, age, gender)
        self.grade = grade
        self.university = university

    def introduce(self):
        super().introduce()
        print(self.grade, self.university)

a = Student("John", 24, "o'gil", 2, "TATU")
a.introduce()


# 3
class Animal:
    def __init__(self, name, age, type):
        self.name = name
        self.age = age
        self.type = type

    def eat(self):
        print(self.name, self.age, self.type)


class Dog(Animal):
    def __init__(self, name, age, type, breed, color):
        super().__init__(name, age, type)
        self.breed = breed
        self.color = color

    def eat(self):
        super().eat()
        print(self.breed, self.color)

    def bark(self):
        print(f"{self.name} hurmoqda")

a = Dog("Julian", 20, "cat", "white", "red")
a.eat()
a.bark()


# 4
class Employee:
    def __init__(self, name, salary, experience):
        self.name = name
        self.salary = salary
        self.experience = experience

    def work(self):
        print(f"{self.name} ishlamoqda")


class Manager(Employee):
    def __init__(self, name, salary, experience, department):
        super().__init__( name, salary, experience)
        self.department = department

    def work(self):
        super().work()
        print(f"Manager {self.department} bo'liminiu boshqarmoqda")

a = Manager("sobr", 233333, "afd", "ajoyib")
a.work()


# 5
class Shape:
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def area(self):
        print(f"Shakl yuzasi aniqlanmagan")


class Rectangle(Shape):
    def __init__(self, name, color, width, height):
        super().__init__(name, color)
        self.width = width
        self.height = height

    def area(self):
        super().area()
        print(f"Yuasi: {self.width + self.height}")

a = Rectangle("A", "red", 10, 20)
a.area()
