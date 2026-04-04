my_fav_num = 3.14


class Sbi:
    def __init__(self, value):
        self._value = value

    def get_value(self):
        return self._value

    def set_value(self, new_value):
        if not isinstance(new_value, int):
            raise TypeError("Value must be an integer")
        self._value = new_value


# acc = Sbi(43)
# print(acc.get_value())
# acc.set_value(54)
# print(acc.get_value())


class ArithmeticOperations:
    def __init__(self):
        self.result = 0

    def add(self, a, b):
        self.result = a + b
        return self.result

    def subtract(self, a, b):
        self.result = a - b
        return self.result

    def multiply(self, a, b):
        self.result = a * b
        return self.result

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        self.result = a / b
        return self.result


op = ArithmeticOperations()
print(op.add(10, 20))
