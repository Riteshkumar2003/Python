# TO CHECK IF TWO INTEGERS ARE EQUAL OR NOT
'''a=int(input("Enter 1st integer:"))
b=int(input("Enter 2nd integer:"))
if(a==b):
    print("Two integers are equal")
else:
    print("Two integers are not equal")'''

# TO CHECK AN INTEGER IS EVEN OR ODD AND NEGATIVE OR POSITIVE

'''a=int(input("Enter an integer:"))
if(a%2==0):
    print("Integer is even")
else:
    print("Integer is odd")


if(a>0):
    print("Integer is positive")
else:
    print("Integer is negative")'''

# TO CHECK DIVISIBILITY OF AN INTEGER BY 7
'''a=int(input("Enter an integer:"))
if(a%7==0):
    print("Integer is divisible by 7")
else:
    print("Integer is not divisible by 7")'''

#TO CHECK GREATEST OF 3 NUMBERS(NESTED)
'''a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
c=int(input("Enter 3rd number:"))
if(a>b):
    if(b>c):
        print(a, "is greatest")

    else:
        print(c,"is greatest")


else:
    if(a>c):
        print(b,"is greatest")
    else:
        print(c,"is greatest")'''

#TO CHECK GREATEST OF 3 NUMBERS
'''a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
c=int(input("Enter 3rd number:"))

if(a>b and b>c):
    print(a, "is greatest")
if(b>a and a>c):
    print(b,"is greatest")
if(c>b and b>a):
    print(c,"is greatest")'''

# TO CONVERT AN UPPER CASE INTO LOWER
'''a=input("Enter a character:")
if(a.isupper()):
    print(a.lower())
else:
    print(a.upper())'''

# TO CHECK A YEAR IS LEAP OR NOT
'''a=int(input("Enter a year:"))
if(a%4==0 and a%100!=0 or a%400==0):
    print(a, "is a leap year")
else:
    print(a,"is not a leap year")'''

# TO CHECK AN ALPHABET IS VOWEL OR CONSONANT
'''a=input("Enter an alphabet:")
l=["a","A","e","E","i","I","o","O","u","U"]
if a in l:
    print(a,"is a vowel")
else:
    print(a,"is a consonant")'''

# TO DETERMINE QUADRANT OF GIVEN COORDINATES:
'''a=int(input("Enter X coordinate:"))
b=int(input("Enter Y coordinate:"))
if(a>0 and b>0):
    print("X and Y are in 1st Quadrant")
elif(a<0 and b>0):
    print("X and Y are in 2nd Quadrant")
elif(a<0 and b<0):
    print("X  and Y are in 3rd Quadrant")
elif(a>0 and b<0):
    print("X and Y are in 4th Quadrant")'''

# TO FIND SUM OF TWO COMPLEX NUMBERS:
'''a=int(input("Enter a number:"))
b=int(input("Enter a number:"))
c=int(input("Enter a number:"))
d=int(input("Enter a number:"))
e=complex(a,b)
f=complex(c,d)
sum=e+f
print("sum of two complex numbers:",sum)'''

#GRADING AND PERCENTAGE OF 5 SUBJECTS:
'''a=int(input("Enter marks obtained in 1st subject:"))
b=int(input("Enter marks obtained in 2nd subject:"))
c=int(input("Enter marks obtained in 3rd subject:"))
d=int(input("Enter marks obtained in 4th subject:"))
e=int(input("Enter marks obtained in 5th subject:"))
per=((a+b+c+d+e)/500)*100
if(100>per and per>=90):
    print("Grade:A")
elif(90>per and per>=80):
    print("Grade:B")
elif(80>per and per>=60):
    print("Grade:C")
elif(60>per and per>=50):
    print("Grade:D")
elif(50>per and per>=40):
    print("Grade:E")
else:
    print("F")'''


            

    
      


    







      


    
