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

# # print("Prediction of home price for area 3800 sqr ft :", lr_model.predict([[3800]]))
# area = int(input("Enter area in sqr ft to predict home price: "))
# predicted_price = lr_model.predict([[area]])
# print("Predicted home price for area", area, "sqr ft is:", predicted_price)

##Testing model
df_test = pd.read_csv('Data/areas.csv')
print("\n\nHome Price Prediction using Linear Regression , for multiple area prediction from areas.csv file")
predicted_prices = lr_model.predict(df_test)
print("Predicted prices for areas in areas.csv file are:\n", predicted_prices)
#give output with area coloum (add second column price in df_test)
df_test['predicted_price'] = predicted_prices
print("\nDataframe with area and predicted prices:\n", df_test)
# transfer df_test into Predictionprice.csv in Data folder
df_test.to_csv('Data/Predictionprice.csv', index=False)
print("\nPredicted prices saved to Data/Predictionprice.csv file")

df_pred = pd.read_csv('Data/Predictionprice.csv')
#now in draw a graph between area(Sqrt.)(X axis) and price(Rs.)(y axis) , also give title to graph Home Price Prediction
import matplotlib.pyplot as plt
plt.xlabel("Area (Sqr. ft)" , fontsize=20)
plt.ylabel("Price (Rs.)",fontsize=20)
plt.title("Home Price Prediction")
plt.scatter(data.area, data.price)  #scatter plot
plt.show()

plt.title("Plotting Predicted Data")
plt.xlabel("Area (Sqr. ft)" , fontsize=20)
plt.ylabel("Price (Rs.)",fontsize=20)
plt.scatter(df_pred.area,df_pred.predicted_price,color = 'red' , marker='+')
plt.plot(df_pred.area,df_pred.predicted_price,color='blue',linestyle='dashdot')
plt.show()







