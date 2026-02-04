##Type of array 1)ones 2)zeros 3)empty 4)full 5)arange 6)reshape
##              7)eye(identity matrix)Diagonal 8)linspace



import numpy as np

# a =np.empty(7)
# print(a) // empty array with random values

# a =np.zeros(7)
# print(a)  // array with all values 0

#a = np.zeros((3,4))
# print(a) // 3x4 array with all values 0

# a = np.ones(7)
# print(a) // array with all values 1

# a =np.empty([2,2])
# print(a) // empty array with random values

# a=np.zeros([2,3])
# print(a)// 2x3 array with all values 0

b=np.full([3,5],420)
print(b) # 3x5 array with all values 420

# c= np.arange(1,21,2)
# print(c) // values between 1 to 20 with step size 2 .. odd numbers

# d= np.arange(0,21,2)
# print(d) // values between 0 to 20 with step size 2 ..even numbers

# e = np.arange(1,101,2)
# print(e)

# print(len(e))

# m= e.reshape(5,10)
# print(m)

# p = np.eye(4)
# print(p) // identity matrix 4x4 diagonal with 1s

# line space 
# a = np.linspace(1,10,num=5)
# print(a)  //5 values between 1 to 10 equally spaced

