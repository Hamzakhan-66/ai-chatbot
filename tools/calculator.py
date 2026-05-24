class Calculator:
    def calculate(self, expression):

        try:
            result = eval(expression)
            return f"Answer: {result}"

        except Exception:
            return "Invalid mathematical expression"