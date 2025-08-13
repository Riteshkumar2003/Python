# ALL EVEN NUMBERS FROM 1 TO 20:
'''a=int(input("Enter a number upto which we want to get series of even numbers:"))
i=1
while(i<=a):
    if(i%2==0):
        print(i,"",end="")
    i=i+1'''

# ALL NUMBERS FROM 1 TO 100 DIVISIBLE BY 7:
'''a=int(input("Enter a number upto which we want to get series of numbers divisible by 7:"))
i=1
while(i<=a):
    if(i%7==0):
        print(i,"",end="")
    i=i+1'''

# TABLE OF A NUMBER:
'''a=int(input("Enter a number whose table we want:"))   
    
for n in range(1,11):
     print(a,"*",n,"=",a*n)'''

# PRINT  SERIES OF NUMBERS USING CONTINUE:

'''for i in range(1,10):
    if(i>3 and i<5):
        continue
    print(i ,"",end="")'''

# PRINT TABLE OF % IN GIVEN FORMAT:
'''a=5
for i in range(1,11):
    print(a,"x",i,"=",a*i)'''

# SUM OF NATURAL NUMBERS UPTO 50:
'''sum=0
for i in range(1,51):
    sum=sum+i
print("Sum of first 50 natural numbers=",sum)'''

# FACTORIAL USING WHILE LOOP
'''n=int(input("Enter a number whose factorial is to be calculated:"))
fac=1
i=n
while(i>=1):
    fac=fac*i
    i=i-1
print(fac)'''    
    
# TO COUNT OF SUM OF DIGITS OF A NUMBER:
'''a=int(input("Enter a number:"))
sum=0
while(a>0):
    r=a%10
    sum=sum+r
    a=a//10
print("Sum of digits of given number:",sum)'''

# TO FIND REVERSE OF A GIVEN NUMBER:
'''a=int(input("Enter a number:"))
rev=0
while(a>0):
    r=a%10
    rev=rev*10+r
    a=a//10
print("Reverse of given number:",rev)'''

# TO CHECK WHETHER A NUMBER IS PERFECT OR NOT:
'''a=int(input("Enter a number:"))
sum=0
i=1
while(i<=a//2):
    if(a%i==0):
        sum=sum+i
    i=i+1
if(sum==a):
    print("Given number is perfect")
else:
    print("Given number is not perfect")'''

# TO CHECK WHETHER A NUMBER IS HARSHAD OR NOT:
'''a=int(input("Enter a number:"))
sum=0
while(a>0):
    r=a%10
    sum=sum+r
    a=a//10
if(a%sum==0):
    print("Given Number is Harshad")
else:
    print("Given number is not Harshad")'''

# TO PRINT ARMSTRONG NUMBER FROM 1 TO 1000:
'''n=int(input("Enter a number upto which we want to get series of armstrong numbers:"))
i=1
while(i<=n):
    sum=0
    temp=i
    while(temp>0):
        l=len(str(temp))
        r=temp%10
        sum=sum+r**l
        temp=temp//10
    
    if(sum==i):
        
        print("Armstrong number upto 1000:",sum)
    i=i+1'''

# TO COMPUTE VALUE OF X^n:
'''X=int(input("Enter a number which is considered as base:"))
n=int(input("Enter a number which is considered as power:"))
a=X**n
print("Base to power:" ,a)'''

# TO CALCULATE VALUE OF nCr:
'''n=int(input("Total number of items:"))
r=int(input("Number of items selected:"))
x=1
y=1
z=1
for i in range(1,n+1):
    x=x*i
for j in range(1,r+1):
    y=y*j
for k in range(1,n-r+1):
    z=z*k
a=x/(y*z)
print("value of" ,n,"C",r,"=",a)'''

# TO GENERATE PROGRAM OF FIBONACCI SERIES:
'''n=int(input("Enter a number upto which you want to get Fibonacci series:"))
f1=0
f2=1
f3=f1+f2
print(f1,"",end="")
print(f2,"",end="")
while(f3<=n):
    print(f3,"",end="")
    f1=f2
    f2=f3
    f3=f1+f3'''

# TO CHECK WHETHER A NUMBER IS PALINDROME OR NOT:
'''n=int(input("Enter a number:"))
rev=0
temp=n
while(n>0):
    r=n%10
    rev=rev*10+r
    n=n//10
if(rev==temp):
    print("Number is palindrome")
else:
    print("Number is not palindrome")'''
    
    
# TO CHECK WHETHER A NUMBER IS ARMSTRONG OR NOT:
'''n=int(input("Enter a number:"))
temp=n
sum=0
l=len(str(n))
while(n>0):
    r=n%10
    sum=sum+r**l
    n=n//10
print(sum)    
if(temp==sum):
    print("Number is armstrong")
else:
    print("Number is not armstrong")'''

#TO CHECK WHETHER A NUMBER IS  PRIME NUMBER OR NOT (USING WHILE LOOP) :
'''n=int(input("Enter a number:"))
sum=0
f=0
i=2
while(i<=n//2):
    if(n%i==0):
        f=1
    i=i+1    
if(f==1):
    print("Number is not prime")
else:
    print("Number is prime")'''

#USING FOR LOOP:
'''n=int(input("Enter a number:"))
f=0
for i in range(2,(n//2)+1):
    if(n%i==0):
        f=1
if(f==1):
    print("Number is not prime")
else:
    print("Number is prime")'''

# TO PRINT ALL PRIME NUMBERS FROM 1 TO N:
'''n=int(input("Enter number upto we want to get prime numbers:"))
i=1
while(i<=n):
    j=2
    f=0
    while(j<=i//2):
        if(i%j==0):
            f=1
        j=j+1
        
    if(f!=1):
        print(i,"",end="")
    i=i+1'''

# TO PRINT SUM OF ALL PRIME NUMBERS FROM 1 TO N:
'''n=int(input("Enter number upto which we want to get sum of prime numbers:"))
i=2
sum=0
while(i<=n):
    j=2
    f=0
    while(j<=i//2):
        if(i%j==0):
            f=1
        j=j+1    
    if(f!=1):
        sum=sum+i
    i=i+1
print("Sum:",sum)'''

#            
    
    

        

        
    
    
    
    
    
    




    

    
        
