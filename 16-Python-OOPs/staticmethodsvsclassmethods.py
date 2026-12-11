from datetime import date

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_birth_year(cls, name, year):
        return cls(name, date.today().year - year)

p = Person.from_birth_year("Jake", 2000)
print(p.name)
print(p.age)


class Person:
    def __init__(self, age):
        self.age = age

    @staticmethod
    def is_adult(age):
        return age >= 18

print(Person.is_adult(20))
p = Person(16)
print(p.is_adult(p.age))



class Employee:
    raise_rate = 1.05 

    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    def apply_raise(self) -> None:
        self.salary *= self.raise_rate

    @classmethod
    def set_raise_rate(cls, rate: float) -> None:
        cls.raise_rate = rate

    @classmethod
    def from_string(cls, emp_str: str) -> "Employee":
        name, salary = emp_str.split("-")
        return cls(name, float(salary))  # Uses `cls(...)`, NOT hardcoded `Employee(...)`


    @staticmethod
    def is_workday(day_num: int) -> bool:
        return 0 <= day_num <= 4  


# Usage
e1 = Employee.from_string("Asha-80000")
e1.apply_raise()
print(e1.salary)                 # 84000.0
print(Employee.is_workday(5))    # False