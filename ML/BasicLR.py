from sklearn import linear_model
#Regression model
reg = linear_model.LinearRegression()

##Data
##X => Represents Features ==> always 2D array
##y => Represents Target/Label(Result) ==> always 1D array
X = [[1], [2], [3], [4], [5],[6]]
y = [2,2.5,4.5,3,5,4.7]  #Supervised Learning ( WE use Features to predict Target/Label)

##Training the model
reg.fit(X, y)

##Predicting the values
result = reg.predict([[5.5]])
print("Predicted value for 5.5 is:", result)


