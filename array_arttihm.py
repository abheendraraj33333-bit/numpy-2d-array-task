import numpy as np
#addition , subtr
"""
a = np.array([i for i in range(1,11)])
print(a)

print(a.reshape((5,2)))
"""


"""
b = np.arange(8).reshape((2,4))
print(b.flatten())"""

"Arithemetic operation "
a = np.array([[2,5,6,3],[5,2,3,6]])
"""b = np.array([[2,3,6,9],[8,6,1,4]])
c  = np.add(a,b)
print(c)"""
"""print(np.subtract(a,b))
print(np.multiply(a,b))
print(np.divide(a,b))
print(np.square(a,b))
print(np.sqrt(a,b))"""


"""a = np.array([[2,5,6,3],[5,2,3,6]]) / 2
#print(np.sum(a,axis = 0))

"sorting in array"

'arrange the elements in ascending or descending order'

print(np.sort(a)[:,::-1])"""

"""
arr = (np.arange(1,21).reshape(5,4))
# arr[row_start:row_stop:step,col_start:col_stop:step]
print(arr [1:3,1:3])

print(arr [2:4,1::])
print(arr [1:4,2::])"""

"""arr = np.array([5,2,3,0,4,9])
print(arr.argmax())
print(arr.argmin())
print(arr.argsort())"""
'''arr2.argmax() >>> return the index of the largest element
arr2.argmin() >>> return the index of the smallest element
arr2.argsort() >>> sort in ascending order and return its index

'''
"""arr_2 = np.array([[5,2,3,6],[6,7,8,1],[19,2,8,0]])
print(arr_2.argmax())
print(arr_2.argmin())
print(arr_2.argmax(axis=0))
print(arr_2.argmin(axis=0))

print(arr_2.argmax(axis=1))"""

"""a = np.array([5,15,9,6,3])
print(np.where(a > 5))"""

"""arr_2 = np.array([[5,2,3,6],[6,7,8,1],[19,2,8,0]])
print(np.where(arr_2 > 5))"""

"""[[ 5  2  3  6]
   [ 6  7  8  1]
   [19  2  8  0]]
   (array([0, 1, 1, 1, 2, 2]), array([3, 0, 1, 2, 0, 2]
   0 row 3 element 
   1 row 0 element"""


arr_2 = np.array([[5,2,3,6],[6,7,8,1],[19,2,8,0]])
print(np.where(arr_2 > 5,"pass","fail"))
print(np.where(arr_2 > 5,"Helooo","hiiiiii"))
"""syntax
np.where(arr > 5,if condtiotn is true, if condition is false )
[['fail' 'fail' 'fail' 'pass']
 ['pass' 'pass' 'pass' 'fail']
 ['pass' 'fail' 'pass' 'fail']]
"""

    