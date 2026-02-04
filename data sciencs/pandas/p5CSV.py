##What is a CSV file?
##A csv (Comma Separated Values) file is a simple text file that has specific format which allows data to be saved in a table strcture format

import pandas as pd

df =pd.read_csv('data sciencs\pandas\Dataset\mydata.csv')
# print(df)

# print(df.to_string())  #to print the entire dataframe

# print(df.head(1))  #to print the first 5 rows of the dataframe

# print(df.loc[0])  #to print the first row of the dataframe

# print(df.loc[[0,1,2,3,4]])  #to print the first 5 rows of the dataframe

# print(df.loc[0:4])


