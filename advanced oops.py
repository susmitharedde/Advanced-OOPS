class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age  

    def get_age(self):
        return self.__age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.__age}")



class Employee(Person):
    def __init__(self, name, age, emp_id):
        super().__init__(name, age)
        self.emp_id = emp_id

    def display(self):
        super().display()
        print(f"Employee ID: {self.emp_id}")


class Manager(Employee):
    def __init__(self, name, age, emp_id, department):
        super().__init__(name, age, emp_id)
        self.department = department

    
    def display(self):
        super().display()
        print(f"Department: {self.department}")


class Company:


    @staticmethod
    def company_name():
        print("Company: Edutech Solution")

    
    def welcome(self):
        print("Welcome to the Company")


m = Manager("Susmitha", 21, "EMP101", "IT")

print("=== Employee Details ===")
m.display()

print("\n=== Encapsulation ===")
print("Age accessed using getter:", m.get_age())

print("\n=== Static Method ===")
Company.company_name()

print("\n=== Instance Method ===")
c = Company()
c.welcome()
