# import numpy as np
# # a = np.array([10,20,30,40,50])
# # print(type(a))
# # print(a) 
# # print(a.shape) ## (5,) 1-D array

# a = np.array([[10,20,30],[40,50,60],[70,80,90,101,102]])

# print(type(a))
# print(a)
# print(a.shape) ## (3, ) 1-D array

import numpy as np

a = np.array([[10,20,30,0,0],
              [40,50,60,0,0],
              [70,80,90,101,102]])

print(type(a))
print(a)
print(a.shape)  # (3, 5)
print(a.ndim)   # 2


