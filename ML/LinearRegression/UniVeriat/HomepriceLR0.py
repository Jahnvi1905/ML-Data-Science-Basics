#Datascience - Preprocessing
import pandas as pd 
data = pd.read_csv('Data/Homeprices.csv')
# print(data)
#print only area column
# print(data['area'])
# print(data.price)  # another way to access price/area column

##Machine Learning - Linear Regression
from sklearn import linear_model

print("Home Price Prediction using Linear Regression , for single area prediction")
lr_model = linear_model.LinearRegression()
X = data[['area']]  # double square brackets to make it 2D array
print("Shape of X(Features):", X.shape)
y = data.price
print("Shape of y(Label):", y.shape) 

##Train the model
lr_model.fit(X, y)

# print("Prediction of home price for area 3800 sqr ft :", lr_model.predict([[3800]]))
area = int(input("Enter area in sqr ft to predict home price: "))
predicted_price = lr_model.predict([[area]])
print("Predicted home price for area", area, "sqr ft is:", predicted_price)

