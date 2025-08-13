#MULTILEVEL INHERITANCE
'''class Fruit:
    def Fruit(self):
        print("Eating fruits is good for health")
class Apple(Fruit):
    def Apple(self);
        print("Eating Apple is good for health")
        super().Fruit()
class Mango(Apple):
    def Mango(self):
        print("Mango is a very tasty fruit")
        super().Apple()
f=Mango()
f.Mango()
Mango.Mango(f)'''

class Bank:
    def __init__(self,Account,Balance):
        self.Account=Account
        self.Balance=Balance
class withdraw(Bank):
    def __init__(self,Account,Balance):
        super().__init__(Account,Balance)
    def withdraw(self,amount):
        self.Balance-=amount
        print("withdrawn")
class Balanceleft(withdraw):
    def __init__(self,Account,Balance):
        super().__init__(Account,Balance)
    def balanceleft(self):
        print(f"Balance left {self.Balance}")
b=Balanceleft(1234,4000)
b.withdraw(200)
b.balanceleft()
print(Balanceleft.mro())


    
        
    

        
        
    
        

        
        
