import numpy as np

arr1 = np.array([1,2,3,4,5])
print(arr1.shape)
print(arr1.ndim)
arr1= arr1.reshape(1,5)
print(arr1.shape)
print(arr1)
print(arr1.ndim)

arr2 = np.array([[1,2,3,4,5] ,[4,5,6,8,9]])
print(arr2.shape)
print(arr2)
print(arr2.ndim)

arr3 = np.arange(0,10,2).reshape(5,1)
print(arr3.shape)
print(arr3)
print(arr3.ndim,  arr3.dtype , arr3.itemsize)



print(np.ones((3,4)))
print(np.eye(3))

arr_1 = np.array([1,2,3,4])
arr_2 = np.array([5,6,7,8])

print(arr_1/arr_2 )
print (arr_1*arr_2)

print(np.mean(arr2[1:,2:]))
print(np.std(arr2))
print(np.median(arr2))
print(arr2 - np.mean(arr2)/np.std(arr2))

print(arr2[arr2 > 2])