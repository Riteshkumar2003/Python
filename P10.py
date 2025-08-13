#VOLUME OF CONE
r=int(input("Radius of cone:"))
h=int(input("Height of cone:"))
l=(r**2+h**2)**(1/2)
volume1=(1/3)*3.14*(r**2)*h

print("Volume of cone",volume1)

#SURFACE AREA OF CONE
area1=3.14*(r**2)+3.14*r*l
print("Surface are of cone:",area1)

#VOLUME OF SPHERE
R=int(input("Radius of Sphere:"))
volume2=(4/3)*3.14*(R**3)
print("Volume of sphere:",volume2)

#SURFACE AREA OF SPHERE
area2=4*3.14*(R**2)
print("Surface area of sphere:",area2)

#VOLUME OF CYLINDER
r1=int(input("Radius of cylinder:"))
h1=int(input("Height of cylinder:"))
volume3=3.14*(r**2)*h1
print("Volume of Cylinder:",volume3)

#SURFACE OF CYLINDER
area3=(2*3.14*r1*(r1+h1))
print("Surface area of Cylinder:",area3)
