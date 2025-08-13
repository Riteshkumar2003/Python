# AREA OF RIGHTANGLED TRIANGLE
b=int(input("Base of triangle:"))
h=int(input("Height of triangle:"))
area=(1/2)*b*h
print("Area of rightangled triangle",area)

# AREA OF SCALENE TRIANGLE
e=int(input("First side of trianle:"))
f=int(input("Second side of trianle:"))
g=int(input("Third side of triangle:"))
s=(e+f+g)/2
Area= (s*(s-e)*(s-f)*(s-g))**(1/2)
print("Area of Scalene Triangle:",Area)
      
