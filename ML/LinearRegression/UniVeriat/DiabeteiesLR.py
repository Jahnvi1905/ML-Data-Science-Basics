from sklearn import datasets, linear_model
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt 
from sklearn.metrics import mean_squared_error


##Data Preprocessing
diabetes = datasets.load_diabetes() 
# print(diabetes.DESCR)
# print("Diabetes data keys:\n", diabetes.keys())
# print(diabetes.data) #features
# print(diabetes.target) #labels
print("Diabetes data shape:", diabetes.data.shape)
# print("Diabetes target shape:", diabetes.target.shape)

# # #Print 1st record
# # print("1st record of diabetes data(features):\n", diabetes.data[0])
# # #print last record
# # print("Last record of diabetes data(features):\n", diabetes.data[441])

# #print 1st 3 records
# print("1st 3 records of diabetes data(features):\n", diabetes.data[0:3])
# #also print shape of 1st 3 records
# print("Shape of 1st 3 records:", diabetes.data[0:3].shape)

#convert it into 3d array using np.newaxis (442, 1, 10)
data_3d = diabetes.data[:, np.newaxis,2]
# print("3D array shape using np.newaxis:", data_3d.shape)

# print 1st column data in 3D array
# print("1st column data in 3D array:\n", data_3d[:10])

diabetes_X_train = data_3d[:-30]# use all rows except last 30 for training
print("diabetes_X_train shape:", diabetes_X_train.shape)

#now take last 30 rows in diabetes_X_test
diabetes_X_test = data_3d[-30:] # use last 30 rows for testing
print("diabetes_X_test shape:", diabetes_X_test.shape)

#now take data_3d_y for labels
data_3d_y = diabetes.data[:, np.newaxis,9]
diabetes_y_train = data_3d_y[:-30]
diabetes_y_test = data_3d_y[-30:]
print("diabetes_y_train shape:", diabetes_y_train.shape)
print("diabetes_y_test shape:", diabetes_y_test.shape)


##Training the Model
regr = linear_model.LinearRegression()
regr.fit(diabetes_X_train, diabetes_y_train)
print("Model trained successfully.")

##Making Predictions
diabetes_y_pred = regr.predict(diabetes_X_test)
print("Predictions made successfully.")
print("Predicted values:\n", diabetes_y_pred)
#print shape of predictions
print("diabetes_y_pred shape:", diabetes_y_pred.shape)

plt.scatter(diabetes_X_train, diabetes_y_train)
plt.plot(diabetes_X_test, diabetes_y_pred)
plt.plot(diabetes_X_test, diabetes_y_test)
plt.show()

print("Mean Squared Error:", mean_squared_error(diabetes_y_test, diabetes_y_pred)) ##Mean Squared Error: 0.0017202713690861243