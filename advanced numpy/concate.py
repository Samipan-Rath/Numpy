import numpy as np

arr_1=np.array([10,20,30])
arr_2=np.array([40,50,60])
print(arr_1)
print(arr_2)
print(np.concatenate((arr_1,arr_2),axis=0))