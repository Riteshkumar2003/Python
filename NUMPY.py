# NUMPY
"""import numpy as np
a=[1,2,3,4,5]
myarr=np.array(a)
print(myarr)
print(type(myarr))"""

'''import numpy as np
myarr=np.array([1,2,3,4,5])
print(myarr)'''

#CREATING 2-D ARRAY USING HARD CODING:
"""import numpy as np
a=[[1,2,3],[4,5,6],[7,8,9]]
array=np.array(a)
print(array)
print("What is the dimension of array ?:",array.ndim)
print("What is the shape of array ?:",array.shape)"""

#SOME FUNCTIONS OF NUMPY:
'''zeros creates an array (both 1-D and 2-D) and fill all the values with 0'''
#1-D
"""import numpy as np
array=np.zeros(5)
print(array)
print(type(array))

#2-D
import numpy as np
array=np.zeros((3,2))
print(array)

'''ones creates an array (both 1-D and 2-D) and fill all the values with 1'''
#1-D
import numpy as np
array=np.ones(10)
print(array)

#2-D
import numpy as np
array=np.ones((4,4))
print(array)"""

'''eye creates an array (both 1-D and 2-D) and fill all the  diagonal values with 1 and rest with 0'''
#1-D
"""import numpy as np
array=np.eye(10)
print(array)"""

#2-D
"""import numpy as np
array=np.eye(5,6)
print(array)"""

''' diag function creates a 2-D array with all the given values as the diagonal elements and rest 0'''
"""import numpy as np
array=np.diag([1,2,3,4,5,6,7])
print(array)"""

''' To get the diagonal elements in a two dimensional array we use diag as a function'''
"""import numpy as np
array=np.diag([10,0,20,35,38])
print(array)
print(np.diag(array))"""

''' randint  this function is used to generate a random number between a given range
syntax: randint(min,max,total_values) max is not included'''

"""import numpy as np
array=np.random.randint(1,30,3) #THIS WILL GENERATE RANDOM VALUES FROM 1 TO 29 OF SIZE #
print(array)"""

''' rand this function is used to generate a random values between 0 to 1
syntax: rand(number_of_values)'''

"""import numpy as np
array=np.random.rand(10)
print(array)""" #OUTPUT MAY BE ANY 5 NUMBERS FROM 0 TO 1 (BOTH ARE EXCLUSIVE)


''' randn this function is used to generate a random values close to 0(zero).This may return a positive
or negative numbers as well
syntax: rand(number_of_values) '''

"""import numpy as np
array=np.random.randn(10)
print(array) """

#INDEXING IN 1 ONE DIMMENSIONAL ARRAY
''' Indexing of 1-D array is same as indexing of list'''
'''import numpy as np
a=[]
size=int(input("How long array do you want:"))
for i in range(size):
    n=int(input("Enter a number:"))
    a.append(n)
rit=np.array(a)
print(rit)
for i in range(rit.size): #size gives size of array
    print(rit[i])'''
    
#SLICING IN 1 DIMENSIONAL ARRAY
'''syntax: array_name[start:end:stop]'''
'''import numpy as np
array=np.array([1,2,3,4,5,6,7])
print(array[1:5])'''

#INDEXING OF 2-D ARRAY
"""import numpy as np
array=np.array([[1,2,6],[2,4,5],[3,7,8]])
print(array)
''' Two ways of doing indexing in 2-D array
1. Indexing using double brackets notation
 e.g : array[0][1]
2.Indexing using single bracket notation
 e.g: array[0,1]'''
print(array[0,0])
print(array[0][1])"""

#SLICING OF 2-D ARRAY
'''import numpy as np
array=np.array([[1,2,3],[0,4,5],[6,7,8]])
print(array)
print(array[0:,0:])
print(array[1:,0:])'''

#RESHAPING DATA
''' Using reshape function'''
# FROM 1-D TO 2-D
'''import numpy as np
array=np.random.randint(5,50,12)
array=array.reshape(4,3)
print(array.shape)
print(array)'''
#FROM 2-D TO 1-D
'''array=array.reshape(12)
print(array)
print(array.ndim)'''

''' If we give -1 as row or column then we are giving liberty
to python to determine no of rows or columns for given rows or columns'''

'''array=array.reshape(-1,4) #THIS WILL DETERMINE NO OF ROWS AUTOMATICALLY.
print(array)
array=array.reshape(6,-1)
print(array)'''

#SEED FUNCTION
''' we know that randit() function generates random numbers .Everytime we run the program ,new
set of random number is generated but what if we want to fix the generation of this random number
In this case we use seed ,this case we use seed , this generates fix set of random numbers'''

"""import numpy as np
np.random.seed(12)
array=np.random.randint(1,100,10)
print(array)"""

#VIEW VS COPY
''' BY DEFAULT WE USE VIEW WHEN WE DO SLICING
THERE IS ONE DIFFERENCE BETWEEN COPY AND VIEW WHEN WE USE VIEW WHILE SLICING
ANY CHANGES MADE IN SUB ARRAY REFLECTS IN MAIN ARRAY BUT WHEN WE USE COPY ANY CHANGES MADE IN
SUB ARRAY DOESN'T REFLECT IN MAIN ARRAY'''
'''import numpy as np'''
#APPLICATION OF VIEW
"""a=np.array([10,20,30,40,50,60,70,80])
slicing=a[3:6]
print(a)
slicing[:]=0
print(a)"""
#APPLICATION OF COPY
"""slicing=a[3:6].copy()
print(a)
slicing[:]=0
print(slicing)"""

#CONDITIONAL SELECTIONS
"""import numpy as np
array=np.arange(1,16)
print(array)
#conditional based statements:
print(array>10)
print(array[array>10])
print(array[array%2==0])
print(array[array==10])
array[array%2==0]=0
print(array)"""

#ARITHMETIC OPERATIONS ON NumPy Array
"""import numpy as np
array=np.arange(1,5)
print(array)
array=array**2
print(array)
array=array+2
print(array)"""

"""import numpy as np
a=np.random.randint(1,30,4).reshape(2,2)
b=np.random.randint(2,60,4).reshape(2,2)
print(a)
print(b)
print(a+b)
print(a*b)"""

#SOME IMPORTANT FUNCTION IN NUMPY
"""import numpy as np
array=np.array([1,2,3,4,5,6,7,8,10])
print(np.min(array)) #RETURNS THE MINIMUM NUMBER
print(np.max(array)) #RETURNS THE MAXIMUM NUMBER
print(np.argmin(array)) #POSITION OF MINIMUM NUMBER
print(np.argmax(array)) #POSITION OF MAXIMUM NUMBER
print(np.sqrt(array)) #RETURNS SQUARE ROOT OF EVERY NUMBER
print(np.sin(array)) #RETURNS sin VALUE OF EVERY NUMBER
print(np.cos(array)) #RETURNS cos VALUE OF EVERY NUMBER"""

#LINSPACE FUNCTION
""" Linspace function returns values between a given rabge and with  a same gap between consecutive
elements
syntax:numpy.linspace(a,b,c) or aliasnumpy.linspace(a,b,c) where a and b both are included and
c is the number of elements we want"""
"""import numpy as np
array=np.linspace(1,2,5)
print(array)"""

#CREATING 2D ARRAY WITH FIXED DATATYPE
"""import numpy as np
np.random.seed(112)
array=np.random.randint(5,50,9).reshape(3,3)
print(array)
print(np.sum(array)) #RETURNS SUM OF THE ARRAY
print(np.min(array)) #RETURNS MAXIMUM OF THE ARRAY
print(np.max(array)) #RETURNS MINIMUM OF THE ARRAY
print(np.max(array,axis=1)) #FIND ROW WISE MAXIMUM '''axis=1 represents row'''
print(np.max(array,axis=0)) #FIND COLUMN WISE MAXIMUM '''axis=0 represents column'''
print(np.sum(array,axis=1))  #RETURNS DUM OF THE ARRAY ROWWISE
print(np.cumsum(array)) #RETURNS CUMULATIVE SUM
print(np.cumsum(array,axis=1)) #RETURNS CUMULATIVE SUM ROW WISE"""

#STACKING OF ARRAY(BOTH 1D AND 2D)
"""import numpy as np
np.random.seed(12)
arr1=np.random.randint(1,50,9).reshape(3,3)
arr2=np.random.randint(2,60,9).reshape(3,3)
print(arr1)
print(arr2)
print(np.hstack((arr1,arr2))) #HORIZONTALLY ARRANGES THE MATRIX
print(np.vstack((arr1,arr2))) #VERTICALLY ARRAMGES THE MATRIX"""

#SOME MORE FUNCTIONS
'''FOR 2D ARRAY'''
"""import numpy as np
np.random.seed(12)
a=np.random.randint(2,60,9).reshape(3,3)
print(a)
print(np.random.shuffle(a))#TO SHUFFLE THE ELEMENTS OF Numpy array
print(np.unique(a)) #TO ELIMINATE THE DUPLICATE ELEMENTS OF ARRAY
print(np.unique(a).size)


'''FOR 1 D ARRAY'''
import numpy as np
np.random.seed(12)
a=np.random.randint(2,50,9)
print(a)
print(np.random.shuffle(a))
print(np.unique(a, return_index=True, return_counts=True))
print(np.unique(a).size)"""

#SEARCHING A ELEMENT IN ARRAY

"""WE CAN SEARCH A VALUE IN AN ARRAY AND IF THE VALUE IS FOUND THE CONCERNED
INDEX IS RETURNED IN THE FORM OF AN ARRAY,TO SEARCH AN ARRAY , WE USE where() METHOD"""
'''import numpy as np
array=np.array([10,20,30,40,40,50,60,40,70])
a=np.where(array==40)
print(a)
b=np.where(array%2==0)
print(b)'''

#SEARCHSORTED
"""searchsorted(): This method performs a binary search in the array and returns the
index where the specified value would be inserted to maintain the search order
import numpy as np
array=np.array([1,2,4,5,6,7,8,9])
a=np.searchsorted(array,3)
print(a)
NOTE: 1. ARRAY MUST BE SORTED TO APPLY searchsorted() method
         2. BY DEFAULT SEARCHING IS DONE IN LEFT TO RIGHT DIRECTION
b=np.searchsorted(array,3,side='right') #TO CHANGE THE DEFAULT DIRESCTION OF SEARCHING
print(b)"""

#QUESTIONS ON NUMPY
'''Q. CREATE ARRAY BOTH 1D AND 2D WHICH CONTAINS VALUE 5 10 TIMES'''

"""import numpy as np
array=np.ones(10)*5 #1D ARRAY
print(array)
array=np.ones(10)*5
array=array.reshape(2,5)
print(array)"""

'''Q. CREATE AN ARRAY AND THEN CONVERT ALL THE EVEN NUMBERS WITH 0'''

"""import numpy as np
np.random.seed(12)
array=np.random.randint(4,60,9)
array[array%2==0]=0
print(array)"""

'''Q. CREATE A 2D ARRAY OF SIZE 3*3 BUT ALL THE ELEMENTS SHOULD BE BETWEEN 0 AND 1'''

"""import numpy as np
array=np.linspace(0,1,9)
array=array.reshape(3,3)
print(array)"""

'''Q. PERFORM THE FOLLOWING SLICING :

INPUT          OUTPUT
1  2  3  4     6  7
5  6  7  8     10 11
9  10 11 12    14 15
13 14 15 16
'''

"""import numpy as np
array=np.arange(1,17)
array=array.reshape(4,4)
print(array)
a=array[1:,1:3]
print(a)"""


'''Q. CONCATENATE 2D ARRAY BOTH VERTICALLY AND HORIZONTALLY'''

"""import numpy as n
array_1=n.arange(3,19).reshape(4,4)
print(array_1)
array_2=n.arange(4,20).reshape(4,4)
print(array_2)
print(n.hstack((array_1,array_2)))
print(n.vstack((array_1,array_2)))"""










