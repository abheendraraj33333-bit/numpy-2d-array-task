import numpy as np

element = np.array([1,2,3,4,5])

print(element.ndim)
print("*****************************************")
element1 = np.array([[1,2,3,4,5],[1,2,3,4,5]])
print(element1)
print("*****************************************")

#two dinematnional array
#array with elements in multiple rows (table like format)
#np.array(np.array([[1,2,3,4,5],[1,2,3,4,5]]))
'# 3 dimentional array (contains multiple 2 dimentional arrays)'
element2 = np.array([
    [[1,2,3,4],[5,6,7,8]],
    [[1,2,3,4],[5,6,7,8]],
    [[1,2,3,4],[5,6,7,8]]

])
print(element2)

print(element2.ndim)
print(element2.dtype) # return the datatype 
print(element2.shape) # return how many 2 dimentional array are present in the array
#, then print how many rows present in the each array 
