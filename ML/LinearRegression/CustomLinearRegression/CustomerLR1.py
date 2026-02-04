import numpy as np
import matplotlib.pyplot as plt

# df = pd.read_csv("data\data.csv" , header  = None)
# # print(df.shape)

# column = df.iloc[:,0]
# print(column)
# print(column.shape)


data = np.genfromtxt("Data/data .csv", delimiter=",")
#print(data.shape) ##(100, 2)

X= data[:, [0]] ##Features
#print(X.shape)  ##(100, 1) ==> 2D list

y= data[:, 1]   ##Labels
#print(y.shape)  ##(100,) ==> 1D list

# plt.scatter(x,y , color = "black")
# plt.xlabel("Hours",color = "red")
# plt.ylabel("Marks", color = "cyan")
# plt.show()

##Hyperparameters
learning_rate=0.00008 
max_ltr = 1000 ##Number of iterations

##Training the model

##Hypothesis function
def h(X, m, b):
    # print("m:", m)
    # print("b:", b)
    return m*X + b  

##Gradient function
def gradient(X, y, m, b):
   y_hat = h(X, m, b)
#    print(y_hat.shape)  ## why (100,1) ? ## 
#    print(y_hat) 
   dm = np.average((y_hat - y) * X)
   db = np.average(y_hat - y)
#    print("dm:", dm)
#    print("db:", db)
   return dm, db 

##Loss function
def loss(X, y, m, b):
    y_hat = h(X, m, b)
    return np.average(np.square(y-y_hat))
##Gradient Descent function
def gradient_descent(X, y, learning_rate, max_ltr):
    m=0.
    b=0.
    for i in range(max_ltr):
        dm ,db = gradient(X, y, m, b)
        m -= learning_rate * dm
        b -= learning_rate * db
        # print("m:", m)
        # print("b:", b)
        loss_value = loss(X, y, m, b)
        print("Loss : ",loss_value)
    return m, b

m,b= gradient_descent(X, y, learning_rate, max_ltr)
print("Slope (m): ", m)
print("Intercept (b): ", b)
