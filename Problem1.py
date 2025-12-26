#calculator
#inputs a,b and opt
class Calculator:
    def __init__(self,a,b,op):
        self.a=a
        self.b=b
        self.op=op.lower()
    def calculate(self):
        if self.op=="add":
            return self.a+self.b
        elif self.op == "sub":
            return self.a - self.b
        elif self.op == "mul":
            return self.a * self.b
        elif self.op == "div":
            if self.b == 0:
                return "Error: Division by zero"
            return self.a / self.b
        else:
            return " Invalid op"
c1=Calculator(2,3,"div")
print(c1.calculate())