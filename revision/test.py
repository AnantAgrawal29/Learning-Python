class User:
    def login(self):
        print("login here ")

    def register(self):
        print("Register here")


class Student(User):
    def enroll(self):
        print("enroll here")

    def feedback(self):
        print("provide feedback")


class Instructor(Student):
    def create(self):
        print("create the course")

    def reply(self):
        print("reply the questions")


class Phone:
    def __init__(self, price, brand, colour):
        print("inside phone class constructor")
        self.price = price
        self.brand = brand
        self.colour = colour

    def buy(self):
        print("buying a phone")


class SmartPhone(Phone):
    def __init__(self, price, brand, colour, os, ram):
        print("inside smartphone class constructor")
        super().__init__(price, brand, colour)
        print("inside smartphone class constructor again")
        self.os = os
        self.ram = ram

    def buy(self):
        print("buying a smartphone")  # method override
        super().buy()  # super method cannot be called outside class


s = SmartPhone(90000, "Sansung", "Blue", "android", 64)


U = User()
stu = Student()
Ins = Instructor()


stu.enroll()
