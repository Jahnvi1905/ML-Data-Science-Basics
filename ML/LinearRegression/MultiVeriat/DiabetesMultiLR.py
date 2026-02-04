from sklearn import datasets, linear_model
import pandas as pd
import numpy as np
from sklearn.metrics import mean_squared_error

# Load the diabetes dataset
diabetes = datasets.load_diabetes()
##now take Dia_x = 9 which shape 442x9 and dia_y = 1 which shape 442x1 with 
Dia_x = diabetes.data[:, :9]
print("Shape of Dia_x:", Dia_x.shape)  # Should be (442, 9)
dia_y = diabetes.data[:,9:10]
print("Shape of dia_y:", dia_y.shape)  # Should be (442, 1)

#now Dia_x_train = 400x9 and Dia_x_test = 42x9 
Dia_x_train = Dia_x[:-42]
Dia_x_test = Dia_x[-42:]
#now dia_y_train = 400x1 and dia_y_test = 42x1
dia_y_train = dia_y[:-42]
dia_y_test = dia_y[-42:]
print("Shape of Dia_x_train:",Dia_x_train.shape)  # Should be (400, 9)
print("Shape of Dia_x_test:",Dia_x_test.shape)    # Should be (42, 9)
print("Shape of dia_y_train:",dia_y_train.shape)  # Should be (400, 1)
print("Shape of dia_y_test:",dia_y_test.shape)    # Should be (42, 1)


model = linear_model.LinearRegression()
model.fit(Dia_x_train, dia_y_train)
dia_y_pred = model.predict(Dia_x_test)
mse = mean_squared_error(dia_y_test, dia_y_pred)
print("Mean Squared Error:", mse)
print("Predicted values:", dia_y_pred)
#shape of dia_y_pred should be 42x1
print("Shape of dia_y_pred:", dia_y_pred.shape)  # Should be (42, 1)


