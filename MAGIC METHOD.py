 #MAGIC METHODS OR DUNDER METHODS:
class Employee:
    def __new__(cls,name,experience,salary):#CLASS METHOD
        """New method creates a new object."""
        print("New object is created")
        inst=object.__new__(cls)
        return inst
    def __init__(self,name,experience,salary):
        print("Object is instantiated")
        self.name=name
        self.experience=experience
        self.salary=salary
    def __str__(self):
        return "Name={},salary={}".format(self.name,self.salary)
    def __repr__(self):
        return f"Employee({self.name},{self.experience},{self.salary})"
    #TECHNICALLY REPR METHOD IS USED TO SHOW THE WAY THROUGH WHICH WE CAN CREATE OBJECT
    def __add__(self,x):
        return self.salary + x.salary
    def __len__(self):
        return len(self.name)
        
e=Employee("Ritesh","10 Years",70000)
p=Employee("Satvik","9 Years",80000)
print(e.name) 
print(e)
print(repr(e))
print(str(e))
print(e.__str__())
print(e.__add__(p))
print(e+p)
print(len(e))

'''class vector:
    def __init__(self,i,j,k):
        self.i=i
        self.j=j
        self.k=k
    def __str__(self):
        return f"{self.i}i+{self.j}j+{self.k}k"
    def __add__(self,x):
        return vector(self.i+x.i, self.j+x.j, self.k+x.k)
    def __mul__(self,x):
        return vector(self.i*x.i,self.j*x.j,self.k*x.k)
v_1=vector(3,5,6)
v_2=vector(1,3,4)
print(v_1)
print(v_1+v_2)
print(v_1*v_2)'''
        
        
