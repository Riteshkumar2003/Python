'''setter method: set values of instance variables.
   getter mtehod: get values of instance variables.'''
'''class Employee:
    def set_Name(self,nm):
        self.name=nm
    def get_name(self):
        print("The name is:",self.name)
e1=Employee()
e2=Employee()
e1.set_Name(input("Enter the name:"))
e2.set_Name(input("Enter the name:"))
print("e1 object is:",e1.__dict__)
print("e2 object is:",e2.__dict__)
e1.get_name()
e2.get_name()'''

class Employee:
    def __init__(self,Name,Id,Salary):
        self.Name=Name
        self.Id=Id
        self.Salary=Salary
    def set_Name(self,name):
        self.Name=name
    def set_Salary(self,salary):
        self.Salary=salary
e1=Employee("Ritesh",310,70000)
print(e1.Name)
print(e1.Salary)
e1.set_Name("Manas")
e1.set_Salary("80000")
print(e1.Name)
print(e1.Salary)
