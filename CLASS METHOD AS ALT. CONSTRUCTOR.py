#CLASS METHOD AS ALTERNATE CONSTRUCTOR
class Employee:
    def __init__(self,Name,Id,salary):
        self.Name=Name
        self.Id=Id
        self.salary=salary
    @classmethod #CLASS METHOD AS ALT.CONSTRUCTOR
    def str_1(cls,str1):
        return cls(str1.split("-")[0],int(str1.split("-")[1]),int(str1.split("-")[2]))
'''str1="Ritesh-312-70000"
e=Employee.str_1(str1)
print(e.Name)
print(e.Id)
print(e.salary)'''
e=Employee("Ritesh",312,70000)
print(e.Name)
print(e.Id)
print(e.salary)

