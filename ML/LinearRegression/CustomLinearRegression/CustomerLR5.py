import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn import preprocessing
from sklearn.preprocessing import normalize
data = np.genfromtxt("Data//home .txt", delimiter=',')
# print(data.shape)             ## (47, 3)
# print(X)
# print(X.shape)          ## (47, 2)


# print(y)
# print(y.shape)          ## (47, 1)

# X1= data[:,[0]]
# X2= data[:,[1]]
# print(X1)
# print(X2)

# min_max_scaler=preprocessing.MinMaxScaler()
# scaled_X=min_max_scaler.fit_transform(X)
# print(scaled_X.shape)                 ##(47, 2)
# scaled_y=min_max_scaler.fit_transform(y)
# print(scaled_y.shape)                 ##(47, 1)
  
data= normalize(data,axis=0)


X= data[:,0:2]      ## Features
y=data[:,2:]           ## Labels
# print(data[:5])
# print(data.shape)                       ##(47, 3)

## HYPER PARAMETER

##Batch Gradient Descent
learning_rate=0.09
max_itr=500

##Stochastic Gradient Descent
s_learning_rate=0.06
s_max_itr=500

# print(data.shape[0])           ## 47
# print(data.shape[1])           ## 3
# temp=(np.zeros(data.shape[1])) 
# print(temp)

# temp_X=(np.ones(data.shape[1])) 
# print(temp_X)                   ## [1. 1. 1.]
# print(temp_X.shape)             ## (3,)

temp_X=np.ones([X.shape[0],X.shape[1]+1])
# print(temp_X.shape)               ## (47, 2)
# print(temp_X[:5])                 
# '''
# [[1. 1. 1.]
#  [1. 1. 1.]
#  [1. 1. 1.]
#  [1. 1. 1.]
#  [1. 1. 1.]]
# '''
# temp_X = np.ones((X1.shape[0], 3))
# temp_X[:, 1:2] = X1
# temp_X[:, 2:3] = X2
# print(temp_X[:5])

temp_X[:,1:]=X
# print(temp_X[:3])
theta=np.zeros((X.shape[1]+1,1))

##make theta of shape (3,1) 
s_theta = np.zeros((X.shape[1]+1,1))
# print(theta) ##(3,1)
# print(theta.shape)
# print(temp_X.shape)  ##(47,3)

#multiplication of two matrices
# print(np.matmul(temp_X,theta).shape)  ##(47,1)

# Hypothesis function


def h(theta,X):
    temp_X=np.ones([X.shape[0],X.shape[1]+1])
    temp_X[:,1:]=X
    # print(temp_X.shape)  ##(47,3)
    return np.matmul(temp_X,theta)
    # print(h(X,theta).shape)   ##(47,1)


def gradient(theta,X,y):
    temp_X=np.ones([X.shape[0],X.shape[1]+1])
    temp_X[:,1:]=X
    d_theta = np.average((h(theta,X)-y)*temp_X, axis=0)
    # print(d_theta)
    # print(d_theta.shape)  ##(3,)
    ##reshape d_theta to (3,1)
    d_theta=d_theta.reshape(d_theta.shape[0],1)
    # print(d_theta.shape)  ##(3,1)
    return d_theta

##loss function
def loss(theta,X,y):
    return np.average(np.square(y - h(theta,X)))

##Batch Gradient Descent function
##nan value issue in loss function after some iterations 

def gradient_decent(theta,X,y,learning_rate,max_itr,gap):
    cost = np.zeros(max_itr)
    
    for i in range(max_itr):
       d_theta = gradient(theta,X,y)
       theta = theta - learning_rate*d_theta
    #    print(theta) 
       cost[i] = loss(theta,X,y)
       if i % gap == 0:
          print("Iteration:", i, " Loss:", loss(theta,X,y))
    return theta,cost

    #    print(theta.shape)  ##(3,1)
    
    

# theta,cost = gradient_decent(theta,X,y,learning_rate,max_itr,100)
# print("Final theta :", theta)
# print("Final cost:", cost)

#############Stochastic Gradient Descent##############

def stochastic_gradient_decent(theta,X,y,learning_rate,max_itr,gap):
    cost = np.zeros(max_itr)
    for i in range(max_itr): ##max_itr=500
        for j in range(X.shape[0]):
            d_theta = gradient(theta,X[j,:].reshape(1,X.shape[1]),y[j,:].reshape(1,y.shape[1]))
            # print(y[j,:].reshape(1,y.shape[1]).shape)   ##(1,1)
            # print(X[j,:].reshape(1,X.shape[1]).shape)   ##(2,)

            theta = theta - learning_rate*d_theta
        cost[i] = loss(theta,X,y)
        if i % gap == 0:
                 print("Iteration:", i, " Loss:", loss(theta,X,y))
    return theta,cost




s_theta,s_cost = stochastic_gradient_decent(s_theta,X,y,s_learning_rate,s_max_itr,100)
print("Final theta :", s_theta)
print("Final cost:", s_cost)

# flg,ax = plt.subplots()
# ax.plot(np.arange(max_itr), cost, 'r')
# ax.legend(loc='upper right',labels=['batch gradient descent'])
# ax.set_xlabel('Iterations')
# ax.set_ylabel('Cost')
# ax.set_title('Error vs. Training Epochs')
# plt.show()