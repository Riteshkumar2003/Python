'''class Employee:
    pass
emp1=Employee()
emp2=Employee()
print(emp1)
print(emp2)

#CREATING EMPLOYEE ATTRIBUTE MANUALLY
emp1.first='corey'
emp1.last='schafer'
emp1.email='abc@gmail.com'
emp1.pay=60000

emp2.first='Ritesh'
emp2.second='Kumar'
emp2.email='bcd@gmail.com'
emp2.pay=40000

print(emp1.pay)
print(emp2.pay)'''

#INIT METHOD
''' Q.WHAT IS METHOD ?
  ANS: ANY FUNCTION USED IN A CLASS IS CALLED METHOD'''

'''Q.WHAT IS INIT METHOD ?
 ANS.INIT METHOD IS A CONSTRUCTOR WHICH INTIALISE THE OBJECT
     OR WE CAN SAY THAT INSTANTIATE THE OBJECT'''

'''Q. WHY WE USE SELF AS FIRST PARAMETER IN METHOD ?
 ANS: IN CLASS,INSTANCE METHOD ALWAYS TAKES INSTANCE AS FIRST
      PARAMETER AND SELF IS REPRESENTATION OF INSTANCE AS
     PARAMETER IN THAT METHOD'''

'''Always take care of parenthesis while calling a method
    if we dont write parenthesis while calling method then it will
    considered as attribute'''

class Employee:
    raise_amount=10 #CLASSVARIABLES OR CLASS ATTRIBUTES
    no_of_employees=0
    def __init__(self,first,last,pay): #CONSTRUCTOR
        self.first=first #INSTANCE ATTRIBUTES
        self.last=last
        self.pay=pay
        Employee.no_of_employees+=1
    def fullname(self):#INSTANCE METHOD
        return "{}{}".format(self.first,self.last)
    def raiseamount(self):
         return int(self.pay*self.raise_amount)
    @classmethod #DECORATOR
    def _raise_amount(cls,amount):
        cls.raise_amount=amount
    @classmethod
    def form_string(cls,emp_str):
        first,last,pay=emp_str.split('-')
        return cls(first,last,pay)
    @staticmethod 
    def working(day): #STATICMETHOD DOESN'T TAKE CLASS OR INSTANCE AS FIRST ARGUMENT
        if day==5 or day==6:
            return False
        return True
    
        

emp1=Employee("Ritesh","Kumar",60000)
emp2=Employee("Rahul","Kumar",40000)
emp_str_1='John-Doe-70000'
emp_str_2='Steve-Smith-30000'
emp_str_3='Jane-Doe-90000'
#first,last,pay=emp_str_1.split('-')
#new_emp_1=Employee(first,last,pay)
new_emp_1=Employee.form_string(emp_str_1)#APPLICATION OF CLASS METHOD
print(new_emp_1.pay)
print("NUMBER OF EMPLOYEES:",Employee.no_of_employees)
print(emp1.fullname()) 
print(emp2.fullname())
print(Employee.fullname(emp1))
#WE CAN ALSO ACCESS INSTANCE METHOD BY USING CLASS BUT WE HAVE TO ENTER INSTANCE AS AN ARGUMENT
print(emp1.raiseamount())
print(emp2.raiseamount())
print(Employee.raise_amount)
Employee._raise_amount(20)
emp1._raise_amount(20)#CALLING CLASS METHOD
print(Employee.raise_amount)
print(emp1.raise_amount)
#WE CAN ACCESS CLASS VARIABLE BY BOTH INSTANCE NAME AS WELL AS BY CLASS NAME
import datetime
my_date=datetime.date(2016,7,11)
print(Employee.working(my_date))
