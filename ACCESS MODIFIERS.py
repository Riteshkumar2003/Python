#ACCESS MODIFIERS:
'''In Python there are 3 types of  access modifiers in python:
1.Public
2.Protected
3.Private

*Public : we can access public variables from any where in the program.
          that is we can override public attributes from global scope.
           syntax: self.attribute=attribute
                    e.g: self.name=name
*Protected: we can access protected variables from derived class or child class or
            subclass.
            syntax: self_attribute=attribute (single underscore)
                    e.g: self_name=name
*Private: we can access private variables or attributes from that class only in
          which these private attributes are present.that is we can override private
          attributes from the class only.
          syntax: self__attribute=attribute (double underscore)
                  e.g: self__name=name'''

 #PUBLIC
'''class Employee:
    def __init__(self,name,experience,salary):
         self.name=name
         self.experience=experience
         self.salary=salary


e=Employee("Ritesh",10,70000)
print(e.name)
print(dir(e))#THIS SHOWS WHAT ARE THE ATTRIBUTES WHICH CAN BE ACCESSED BY OBJECT'''

#PROTECTED
'''class Employee:
    def __init__(self,name,experience,salary):
        self._name=name
        self._experience=experience
        self._salary=salary
class DEVELOPER(Employee):
    def __init__(self,name,experience,salary,Programming_lang):
        super().__init__(name,experience,salary)
        self.Programming_lang=Programming_lang
e=DEVELOPER("Ritesh","10 years",70000,"Python")
print(dir(e))
print(e.Programming_lang)
e._salary="1Lakh" #OVERRIDING PROTECTED ATTRIBUTE
print(e._salary)'''

#PRIVATE
class Employee:
    def __init__(self,name,experience,salary):
        self.__name=name
        self.__experience=experience
        self.__salary=salary
e=Employee("Ritesh","10 years",70000)
#print(e.__name)#THIS WILL SHOW ERROR BECAUSE WE CAN'T ACCESS PRIVATE ATTRIBUTES BEYOND THE CLASS
print(dir(e))
e._Employee__salary="1 lakh" #OVERRIDING PRIVATE ATTRIBUTE
print(e._Employee__name)#WE CAN ACCESS PRIVATE VARIABLES INDIRECTLY.
print(e._Employee__salary)#NAME MANGLING

         
