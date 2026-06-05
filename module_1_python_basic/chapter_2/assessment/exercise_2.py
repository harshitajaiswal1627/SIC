class Employee:
    def __init__(self, name , salary):
        self.__name=name
        self.__salary=salary
    def __str__(self):
            return f'Employee(Name={self.__name}, Salary={self.__salary})'
    def set_salary(self,salary):
            if salary>0:
                self.__salary=salary
            else:
                print('Salary must be greater than zero')
    def get_salary(self):
            return self.__salary
employee1=Employee('Alice',50000)
employee2=Employee('Bob',65000)
print(employee1)
print(employee2)
print('\nAfter salary increment:')
employee1.set_salary(95000)
print(employee1)
employee2.set_salary(-30000)
print(f'Current Salary:{employee2.get_salary()}')
