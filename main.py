class Market:
    def __init__(self, name, income):
        self.name = name
        self.__income = income

    @property
    def income(self):
        return self.__income


    @income.setter
    def income(self, new_income):
        self.__income = new_income


m1 = Market("Korzinka", 100000)

res = m1.income
print(res)

m1.income = 150000
print(m1.income)
