import numpy as np

#take numpy array with 6 x 10 values and print its shape
arr = np.array([[10, 20, 30, 40, 50, 60, 70, 80, 90, 100],
                [110, 120, 130, 140, 150, 160,170, 180, 190, 200],
                [210, 220, 230, 240, 250, 260,  270, 280, 290, 300],
                [310, 320, 330, 340, 350, 360,370, 380, 390, 400],
                [410, 420, 430, 440, 450, 460,470, 480, 490, 500],
                [510, 520, 530, 540, 550, 560,570, 580, 590, 600]])
# print("Array:\n", arr)
# print("Shape of array:", arr.shape)
x = arr[:,np.newaxis]  
print("Shape of 3D array:", x.shape)
rec1= arr[:,np.newaxis,0]
print(" 3D array:", rec1)


y = arr[np.newaxis, :]
print("Shape of 3D array:", y.shape)
rec2 = arr[np.newaxis,:,0]
print(" 3D array:", rec2)

