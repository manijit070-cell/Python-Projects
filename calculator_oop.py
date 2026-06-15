class Calculator:
    """
    A simple Object-Oriented Calculator to demonstrate classes, 
    methods, and basic exception handling in Python.
    """
    def __init__(self):
        self.history = []

    def add(self, a, b):
        res = a + b
        self.history.append(f"{a} + {b} = {res}")
        return res

    def subtract(self, a, b):
        res = a - b
        self.history.append(f"{a} - {b} = {res}")
        return res

    def multiply(self, a, b):
        res = a * b
        self.history.append(f"{a} * {b} = {res}")
        return res

    def divide(self, a, b):
        try:
            res = a / b
            self.history.append(f"{a} / {b} = {res}")
            return res
        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")
            return None

    def show_history(self):
        print("--- Calculation History ---")
        if not self.history:
            print("No calculations performed yet.")
        for record in self.history:
            print(record)

if __name__ == "__main__":
    calc = Calculator()
    print("Addition: 10 + 5 =", calc.add(10, 5))
    print("Division: 20 / 4 =", calc.divide(20, 4))
    print("Division by Zero: 10 / 0 =", calc.divide(10, 0))
    calc.show_history()
