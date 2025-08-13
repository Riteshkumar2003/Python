import numpy as np
arr1 = np.array([[2,0,3],[4,1,8],[7,8,9]])
arr2 = np.array([[10,20,30],[50,60,70],[90,60,80]])
arr3 = np.multiply(arr2,arr1)
print(arr3)
print(arr1.transpose())
print(arr2.transpose())
arr1_inv = np.linalg.inv(arr1)
print(arr1_inv)
arr2_inv = np.linalg.inv(arr2)
print(arr2_inv)

