#OPERATOR OVERLOADING:
'''class Book:
    def __init__(self,title,pages):
        self.title=title
        self.pages=pages

    def __add__(self,other):
        total=self.pages+other.pages
        return total
b1=Book("One Indian girl",300)
b2=Book("making india awesome",200)
print("Total number of pages:",b1+b2)'''



'''class Book:
    def __init__(self,title,pages):
        self.title=title
        self.pages=pages

    def __add__(self,other):
        total=self.pages+other.pages
        return Book("Total Pages",total)
    def __str__(self):
        print("Total Pages:",str(self.pages))
b1=Book("One Indian girl",300)
b2=Book("making india awesome",200)
b3=Book("Half Girlfriend:",400)
print("Total number of pages:",b1+b2+b3)'''


class Hotel:
    def __init__(self,name,fare):
        self.name=name
        self.fare=fare
    def __gt__(self,other):
        return self.fare>other.fare
h1=Hotel("Taj hotel",20000)
h2=Hotel("Pamchratna",10000)
print(h1>h2)
