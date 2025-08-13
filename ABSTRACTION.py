from abc import ABC,abstractmethod # WE HAVE IMPORTED ABC CLASS AND abstractmethod from abc module
class car(ABC):#CREATING ABSTRACT CLASS
    @abstractmethod
    def mileage(self): #ABSTRACT METHOD #THIS IS SIGNATURE
        pass #ONLY DECLARATION IS MADE HERE, IMPLEMENTATION WILL BE IN SUBCLASSES
    def color(self):
        print("white")
class Hundai(car):
    def mileage(self):
        print("Mileage is 30Kmph") #IMPLEMENTATION OF ABSTRACT METHOD
    
class Maruti(car):
    def mileage(self):
        print("Mileage is 40kmph")

class Mahindra(car):
    def mileage(self):
        print("Mileage is 50kmph")

class Duster(car):
    def mileage(self):
        print("Mileage is 55kmph")

#c1=car() #WE CAN'T CREATE OBJECT OF ABSTRACT CLASS
c2=Hundai()
c2.mileage()
c2.color()

from abc import ABC,abstractmethod

class CMD(ABC):
    @abstractmethod  #INTERFACE : IT IS A ABSTRACT CLASS WHICH CONSIST ONLY ABSTRACT METHODS 
    def cd(self):
        pass
    def exit(self):
        pass
class child(CMD):    
