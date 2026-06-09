class Calculator:

    num=10
    def __init__(self, a: object, b: object) -> None:
        self.num1=a
        self.num2=b
        print("my fisrt constructor")

    def getData(self):
        print("Get Datta")

    def sumation(self):
        return self.num1+self.num2+ self.num


obj= Calculator(5, 9)
print(obj.sumation())
obj.getData()
obj2= Calculator(5, 7)
print(obj2.sumation())