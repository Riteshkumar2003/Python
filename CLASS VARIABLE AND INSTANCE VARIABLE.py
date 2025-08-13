class Employee:
    company_name="Apple" #CLASS VARIABLE
    def __init__(self,Name,Id,salary):
        self.Name=Name #INSTANCE VARIABLE
        self.Id=Id
        self.salary=salary
    def __str__(self):
        print(f"Name={self.Name},Id={self.Id},Salary={self.salary}")
    @classmethod
    def variable_change(cls,name):
        cls.company_name=name
e=Employee("Ritesh",300,70000)
e.company_name="Microsoft"
e.__str__()
print(Employee.company_name)
Employee.variable_change("Google")
e.variable_change("Adobe")
print(Employee.company_name)
        
#WE CAN ACCESS CLASS METHOD BY USING OBJECT NAME AS WELL AS CLASS NAME
