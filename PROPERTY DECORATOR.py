class Employee:
    def __init__(self,Name,Id,salary):
        self.Name=Name
        self.Id=Id
        self.salary=salary
    @property #BY USING PROPERTY DECORATOR WE CAN ACCESS METHOD AS ATTRIBUTE
    def email(self):
        print(f"{self.Name}.{self.Id}@gmail.com")

e=Employee("Ritesh",230,80000)
print(e.email)# THIS WILL GIVE EMAIL ALONG WITH NONE BECOZ WE HAVEN'T RETURNED ANYTHING FROM FUNCTION.
e.email
