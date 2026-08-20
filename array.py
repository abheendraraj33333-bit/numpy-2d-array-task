#array_name = np.array([])
import numpy as np
arr = np.array([1,2,3,4])
print(arr.shape)
print(arr.ndim)


#array contains a sinlge row of elements 
# it can be termed as 1 dimentional array

arr_2 = np.array([[1,2,3,4],[5,6,7,8]])
print(arr_2.shape)
print(arr_2.ndim)

#array contains 2 rows of elements (rows and columns) a table like structure 
# can be termed as 2 dimentional array

# 3 - dimensional array
# An array contains more than one 2-d array can be termed as 3-d array
arr_3 = np.array([
[[1,2,3,4], [5,6,7,8]],
[[1,2,3,4], [5,6,7,8]],
[[1,2,3,4], [5,6,7,8]]])
print(arr_3)
print(arr_3.shape)
print(arr_3.ndim)


# Zero matrix
# ===========

m_1 = np.zeros((3,4),dtype= int)
print(m_1) # float64

# Ones matrix (matrix having all elements as 1)
#

m_2 = np.ones((4,3),dtype= int)

# full matrix
#

# np.full(shape,value,dtype)
print(np.full((3,4),5,dtype= int))


# Identity matrix(rows and columns should be equal)

print(np.identity(n=3,dtype= int))
# [[1 0 0]
# [0 1 0]
# [0 0 1]]

print(np.eye(N=4, dtype= int))