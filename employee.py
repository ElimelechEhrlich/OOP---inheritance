class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def add_bonus(self):
        self.salary += self.bonus

class Developer(Manager):
    def __init__(self, name, salary, bonus, overtime):
        super().__init__(name, salary, bonus)
        self.overtime = overtime
    
    def add_overtime_payment(self):
        self.salary += self.overtime


a = Developer('ELI', 1000, 200, 300)
a.add_bonus()
a.add_overtime_payment()
print (a.salary)