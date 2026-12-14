class Calculator:
    def  add(self,a,b):
        print("Addition of",a, "&",b,"=",a+b)
    def subtraction(self,a,b):
        print("Substraction of",a,"&",b,a-b)
    def multiplication(self,a,b):
        print("Multiplication of",a,"&",b,a*b)
    def division(self,a,b):
        print("Division is",a/b)

c1=Calculator()
c1.add(a=5, b=3)
c1.subtraction(a=5, b=3)
c1.multiplication(a=5, b=3)
c1.division(a=5, b=3)
