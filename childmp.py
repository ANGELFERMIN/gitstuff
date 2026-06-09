from opps import Calculator


class Child(Calculator):
    nun3= 200

    def __init__(self):
        Calculator.__init__(self,9,6)

    def get_alldata(self):
        return self.nun3 + self.num  + self.sumation()


obt = Child()
print(obt.get_alldata())