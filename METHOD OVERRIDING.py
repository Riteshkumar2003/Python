#METHOD OVERRIDING
class Area:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.breadth*self.length
class circle(Area):
    def __init__(self,radius):
        self.radius=radius
        super().__init__(radius,radius)
    def area(self):
        return 3.14*super().area() #METHOD OVERRIDING
e=Area(5,6)
print(e.area())
f=circle(5)
print(f.area())


    
