class Employee:
    def __init__(self,role,dept,salary):
        self.role=role
        self.dept=dept
        self.salary=salary
    def Showdeltails(self):
        print("role:",self.role,"dept:",self.dept,"salary:",self.salary)
e1=Employee("accountant","sales",90000)
e1.Showdeltails()
class Engineer(Employee):
    def __init__(self, role, dept, salary,name,age):
        super().__init__(role, dept, salary)
        self.name=name
        self.age=age
en1=Engineer("accountant","sales",90000,"Ayyappa",21)
print(en1.role)
en1.Showdeltails()