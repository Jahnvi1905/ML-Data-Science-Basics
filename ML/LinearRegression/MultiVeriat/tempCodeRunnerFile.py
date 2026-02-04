from sklearn import datasets, linear_model
import pandas as pd
import numpy as np

# Load the diabetes dataset
diabetes = datasets.load_diabetes()
##now take Dia_x = 9 which shape 442x9 and dia_y = 1 which shape 442x1 with use of np.newaxis
Dia_x = diabetes.data[:, :9]
print("Shape of Dia_x:", Dia_x.shape)  # Should be (442, 9)
dia_y = diabetes.target[:, np.newaxis]
print("Shape of dia_y:", dia_y.shape)  # Should be (442, 1)
