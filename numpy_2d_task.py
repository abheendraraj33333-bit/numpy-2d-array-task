import numpy as np
arr = np.array([
 [10, 25, 30, 45],
 [15, 20, 35, 40],
 [50, 60, 55, 70],
 [80, 75, 90, 65]
])
#1 
print (arr)
#2
print(arr.ndim)
#3
print(arr.shape)
#4
print(arr.size)
#5
print(arr.dtype)
#6
print(arr[1:2,2:3])
#7
print(arr[0])
#8
print(arr[-1])
#9
print(arr[:,0])
#10
print(arr[0:2,1:3])
#11
print(np.sum(arr))
#12
print(np.max(arr))
#13
print(np.min(arr))
#14
print(np.mean(arr))
#15
print(np.sum(arr,axis=0))
#16
print(np.sum(arr,axis=0))
#17
print(np.argmax(arr))
#18
print(np.argmin(arr))
#19
print(np.argsort(arr,axis=1))
#20
print(np.argsort(arr,axis=0))
#21
print(np.square(arr))
