class Employee:
    def __init__(self,Name,Id,salary):
        self.Name=Name
        self.Id=Id
        self.salary=salary

class Developer(Employee):
    def __init__(self,Name,Id,salary,language):
        super().__init__(Name,Id,salary)
        self.language=language
    def show(self):
        print(f"Employee={self.name},Id={self.Id},salary={self.salary},designation={self.language}")    
class Manager(Employee):
    def __init__(self,Name,Id,salary,designation):
        super().__init__(Name,Id,salary)
        self.desingnation=designation
    def show(self):
        print(f"Employee={self.name},Id={self.Id},salary={self.salary},designation={self.designation}")
class Industry(Manager,Developer):
    print("Industry runs by cooperation of Manager and Developer")
i=Industry("Ritesh",410,70000,"Python")
i.show()
    
    
