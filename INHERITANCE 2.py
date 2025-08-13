class Employee:
    def __init__(self,name,id):
        self.name=name
        self.id=id

    def showdetails(self):
        print(f"The name of Employee: {self.id} is {self.name}")

class Programmer(Employee):
    def showLanguage(self):
        print("The default language is Python")
e1=Employee("Rohan Das",400)
e1.showdetails
e2=Programmer("Harry",4100)
e2.showdetails()
e2.showLanguage()
#e1.showLanguage()
#THIS WILL SHOW ERROR BECAUSE EMPLOYEE CLASS HAS NO METHOD AS showLanguage
