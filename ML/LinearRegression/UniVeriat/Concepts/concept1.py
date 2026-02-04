import numpy as np

#take numpy single diamentional array with 6 values and print its shape
arr = np.array([10, 20, 30, 40, 50, 60])
# print("Array:", arr)
# print("Shape of array:", arr.shape)

x = arr[np.newaxis, :]  # add new axis to make it 2D array (1 row, 6 columns)
print("2D Array using np.newaxis:\n", x)
print("Shape of 2D array:", x.shape)

y = arr[:, np.newaxis]  # add new axis to make it 2D array (6 rows, 1 column)
print("2D Array using np.newaxis:\n", y)
print("Shape of 2D array:", y.shape)