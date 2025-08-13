class Dog:
    #CLASS ATTRIBUTE
    species="Canis familaris"

    def __init__(self,name,age): #FIRST PARAMETER OF INIT CONSTRUCTOR SHOULD BE SELF
        self.name=name
        self.age=age
    #INSTANCE METHOD    
    def show(self): #FIRST PARAMETER OF INSTANCE METHOD SHOULD BE SELF
        print("Name:",self.name)
        print("Age:",self.age)
        
    def description(self):
        return f"{self.name} is {self.age} years old" #A NEW WAY TO DO STRING FORMATTING.

e=Dog("Labrador",4)
e.show()
e.description()
print(e.name)#WE CAN ACCESS INSTANCE ATTRIBUTES BY USING SYNTAX: "objname.attributename"
print(e.age)
print(e.species)#WE CAN ACCESS CLASS ATTRIBUTES BY USING SYNTAX: "objname.attributename"
e.name="BullDog" #WE CAN UPDATE THE VALUES OF ATTRIBUTES
e.age=10
print(e.name)
print(e.age)
print(isinstance(e,Dog))#ISINSTANCE TAKES TWO ARGUMENTS ONE IS OBJECT NAME AND SECOD IS CLASS NAME
