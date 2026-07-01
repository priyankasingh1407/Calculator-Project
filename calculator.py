class Addition:
    def add(self, a, b):
        print("Addition :", a + b)


class Subtraction:
    def subtract(self, a, b):
        print("Subtraction :", a - b)


class Multiplication:
    def multiply(self, a, b):
        print("Multiplication :", a * b)


class Calculator(Addition, Subtraction, Multiplication):
    pass


cal = Calculator()

cal.add(10, 5)
cal.subtract(10, 5)
cal.multiply(10, 5)