#PANDAS

#(A). SERIES
"""import pandas as pd
import numpy as np
obj1=pd.Series(range(5))
print(obj1)
obj2=pd.Series([5,10,15,20])#LIST
print(obj2)
obj3=pd.Series((4,6,8,10)) #TUPLE
print(obj3)
obj4=pd.Series(['O','H','O'])
print(obj4)
obj5=pd.Series("YOU ARE SO FUNNY") #ONLY ONE INDEX WILL BE ASSIGNED.
print(obj5)
obj6=pd.Series(["I","am","laughing"])#MULTIPLE STRINGS
print(obj6)
array=np.arange(3,13,3.5) #Syntax:arange(start,end,step_value)
print(array)
obj7=pd.Series(array)
print(obj7)
obj8=pd.Series({'A':50,'C':52})
print(obj8)"""

#SCALAR VALUE
"""import pandas as pd #Series mein "S" capital hota hai
obj1=pd.Series(15,index=range(1,6,2))#IF WE USE SCALAR VALUE THEN WE HAVE TO ALSO PROVIDE INDEX ALONG WITH DATA
print(obj1)
obj2=pd.Series(50000,index=['QTR1','QTR2','QTR3','QTR4'])
print(obj2)
obj3=pd.Series(200,index=range(2020,2029,2))
print(obj3)"""

#SERIES ATTRIBUTES
"""import pandas as pd
import numpy as np
array=[31,28,31,30]
month=['Jan','Feb','Mar','Apr']
obj1=pd.Series(array,index=month)
print(obj1)
''' index attribute returns of the pandas series'''
print(obj1.index)
''' values attribute returns value or data of the pandas series'''
print(obj1.values)
obj2=pd.Series([3.5,6.5,8])
obj3=pd.Series([6.5,np.NaN,2.34])
'''dtype returns data type of the object in pandas series'''
print(obj2.dtype)
print(type(obj2))
print(type(obj2.shape),obj3.shape)#SHAPE GIVES TOTAL NUMBER OF ELEMENTS IN THE FORM OF TUPLES
print(obj2.ndim)
print(type(obj2.size),obj3.size) #SIZE GIVES TOTAL NUMBER OF ELEMENTS IN THE FORM OF INTEGER
print(obj2.nbytes)
'''Float takes 8 bytes'''
obj3=pd.Series()
print(obj3.empty)#RETURNS True BOOLEAN VALUE
print(obj2.empty)#RETURN False BOOLEAN VALUE"""

#SLICING AND INDEXING OF SERIES
"""import pandas as pd
obj1=pd.Series([5,10,15,20])
print(obj1)
#Accessing Individual elements
print(obj1[0])
print(obj1[1:3]) #INDEXING OF PANDAS SERIES IS SAME AS OF LIST
#Modifing Series Value
obj1[1]=40
obj1[2]=50
print(obj1)
#RENAMING INDEXES
obj1.index=['A','B','C','D']
print(obj1"""
'''head() first n rows of pandas object
tail() last n rows of pandas object'''
'''print(obj1.head(2))
print(obj1.tail(2))'''
#VECTOR OPERATION
"""import pandas as pd
obj2=pd.Series([2,3,4,5])
obj3=pd.Series([3,6,7,8])
'''Arithmetic operations will only perform on pandas objects of matching indexes'''
print(obj2+obj3)"""

#CONDITIONALS
"""import pandas as pd
info=pd.Series(data=[31,41,51])
print(info)
print(info>40)
print(info[info>40])
#SORTING
print(info.sort_values())
print(info.sort_values(ascending=False))
print(info.sort_index())"""

#(B).DATAFRAMES
'''Series is one dimmensional array
DataFrame is two dimmensional array'''
import pandas as pd
#CREATING DATAFRAME OBJECT USING 2D DICTIONARY
"""dict1={'student':['Amit','Akash','Ramesh'],'marks':[80,90,95],'Sports':['cricket','football','hockey']}
df=pd.DataFrame(dict1)
print(df)
dict2={'Section':['A','B','C','D'],'contri':[6700,5600,5000,5200]}
d=pd.DataFrame(dict2)
print(d)
dict3={'sales':{'name':'Ritesh','age':20,'sex':'Male'},'marketing':{'name':'Rishabh','age':19,'sex':'Male','salary':50000}}
e=pd.DataFrame(dict3)
print(e)"""
#CREATING DATAFRAME OBJECT FROM LIST OF DICTIONARY
"""import pandas as pd
dict1={"Roll":101,"Name":"Ram","Marks":95}
dict2={"Roll":102,"Name":"Shyam","Marks":98}
dict3={"Roll":103,"Name":"Ritesh","Marks":90}
list1=[dict1,dict2,dict3]
df=pd.DataFrame(list1,index=["Sec A","Sec B","Sec C"])
print(df)"""

#CREATING DATAFRAME FROM 2D LIST6
"""import pandas as pd
list1=[[10,20,30],[40,50,60],[70,80,90]]
df=pd.DataFrame(list1)
print(df)
d=pd.DataFrame(list1,index=["row1","row2","row3"],columns=["col1","col2","col3"])
print(d)"""

#CREATING DATAFRAME OBJECT FROM 2D ndarray
"""import pandas as pd
import numpy as np
array1=np.array([[10,20,30],[40,50,60]])
print(array1)
df=pd.DataFrame(array1)
print(df)
df=pd.DataFrame(array1,columns=["one","two","three"],index=["First","Second"])
print(df)"""

#CREATING DATAFRAME OBJECT FROM 2D DICTIONARY INLOVING SERIES
"""import pandas as pd
staff=pd.Series([20,36,44])
salary=pd.Series([10000,15000,20000])
school={'People':staff,'Amount':salary}
df=pd.DataFrame(school)
print(df)"""

#CREATING DATAFRAME OBJECT FROM ANOTHER DATAFRAME OBJECT
"""import pandas as pd
df=pd.DataFrame([[10,20,30],[40,50,60]])
print(df)
df_1=pd.DataFrame(df)
print(df_1)"""

#ACCESING INDIVIDUAL ELEMENT

import pandas as pd
pop=[10000,12000,15000,20000]
hop=[1500,2000,1800,1700]
schools=[7500,7800,5600,6500]
dict1={"Population":pop,"Hospitals":hop,"Schools":schools}
df=pd.DataFrame(dict1,index=["Delhi","Noida","Chennai","Kolkata"])
print(df)
#Accesing individual elements
print(df.Population["Delhi"])
print(df.at["Delhi","Population"])
print(df.Hospitals["Chennai"])

#ADDING OR MODIFING A COLUMN
df['density']=[5125,1714,1800,2000]
'''Updating column'''
#df.loc[:,"Density"]=[1500,1600,1700,1800]
#UPDATING A ROW
#df.at['Banglore',:]=1200

print(df)

del df['density']
print(df)#DELETING A COLUMN
del df['Population']
print(df)
#DELETING ROWS USING INDEXES NAHIN AAYA
#RENAMING A ROW/COLUMN
df.rename(index={'Delhi':'Haryana','Chennai':'Goa'},inplace='True')#RENAMING A ROW #inplace='True' will reflect change on original database
df.rename(columns={'Population':'popu'},inplace='True') #RENAMING A COLUMN
print(df)

#SELCTING/ACCESSING DATAFRAME COLUMNS AND ROWS
#LOC FUNCTION IS FUNCTION IS USED WHEN NAME OF ROWS AND COUMNS IS KNOWN
'''Syntax: dataframeobject.loc[start row:end row,start col:end col]'''
print(df.loc['Haryana',:]) 
print(df.loc['Haryana':'Kolkata',:])#ACCESSING ROWS
print(df.loc[:,'Hospitals':])#ACCESSING COLUMNS
print(df.loc['Haryana':'Kolkata','Hospitals':'Schools'])
#ILOC FUNCTION IS USED WHEN NAMES OF ROWS AND COLUMNS IS UNKNOWN
'''syntax: dataframeobject.iloc[start row index:end row index,start col index: end row index]
end row index and end column index is excluded'''
print(df.iloc[0:2,0:2])#"""


#DATAFRAME ATTRIBUTES

"""import pandas as pd
mar={"age":25,"name":"Neha","Sex":"Female"}
sks={"age":24,"name":"Rohit","Sex":"Male"}
df=pd.DataFrame({"Marketing":mar,"Saks":sks})
print(df)
print(df.index) #SHOWS ROWS
print(df.columns) #SHOWS COULMNS
print(df.axes) #SHOWS BOTH COLUMNS AND ROWS
print(df.dtypes) #SHOWS DATA TYPE OF OBJECT
print(df.size) #RETURNS TOTAL NUMBER OF ELEMENTS IN DATAFRAME
print(df.shape) #RETURNS SHAPE (row X column of 2D array)
print(df.ndim) #RETURNS NO OF AXIS
print(df.empty)
print(len(df)) #RETURNS NO OF ROWS
print(df.count())#RETURNS COUNT OF NaN VALUE IN ROW
print(df.count(0))
print(df.count(axis='index'))
print(df.count(1)) #RETURNS NO OF COLUMNS
print(df.count(axis='columns')) #RETURNS COUNT OF NaN VALUE IN COLUMN
print(df.T)
''' TRANSPOSITION MEANS ROW=COLUMS
                        COLUMNS=ROW'''
print(df.values) #REPRESENTS VALUES IN NUMPY ARRAY"""

#ITERATION IN DATAFRAME OBJECT

#iterrows() iterate row wise
"""import pandas as pd
sale={"Year1":{"QTR1":5000,"QTR2":6000,"QTR3":60000},"Year2":{"QTR1":7000,"QTR2":8000,"QTR3":5500}}
df=pd.DataFrame(sale)
print(df)
for (a,b) in df.iterrows():
    print("Row Index:",a ,"\nValue=\n",b)
for (a,b) in df.iteritems():
    print("Column Index:",a ,"\nValue=\n",b)"""

"""Q. WE CAN ALSO PRINT INDIVIDUAL COLUMN FOR EXTRACTED ROW USING ITERROWS BY USING
ROWSERIES ?"""

'''import pandas as pd
dict_1={"Name":["Ritesh","Saurabh","Shashwat"],"Marks":[80,100,96]}
df=pd.DataFrame(dict_1)
for (a,b) in df.iterrows():
    print( b["Marks"])''' #RETRIVING MARKS ONLY

#BINARY OPERATIONS IN DATAFRAME
"""import pandas as pd
data1={'A':[1,4,7],'B':[3,4,5],'C':[6,7,9]}
df1=pd.DataFrame(data1)
print(df1)
data2={'A':[4,5,6],'B':[6,7,8],'C':[10,20,30]}
df2=pd.DataFrame(data2)
print(df2)
data3={'A':[5,6,7],'B':[7,8,9]}
df3=pd.DataFrame(data3)
print(df3)
print(df1+df2)
print(df1.add(df2))
print(df1-df2)
print(df1.rsub(df2))#REVERSING MEANS df2-df1
print(df1.mul(df2))
print(df1.rmul(df2))
print(df1.div(df2))
print(df1.rdiv(df2))
print(df1+df3) #NaN is more powerful than integer
"""




      




                



