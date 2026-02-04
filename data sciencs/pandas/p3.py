import pandas as pd

# data = {"Calories" : [420,840,300],
#         "Duration" : [50,40,45]}

# df = pd.DataFrame(data)

# print(df)

data = {"Calories" : [420,840,300,400,500],
        "Duration" : [50,40,45,67,56]} ## operate through dictionary

##df = pd.DataFrame(data , index=['Day1','Day2','Day3'])

##df = pd.DataFrame(data)

#print(df)
# print(df.loc[0]) ## record location loc
# print(df.loc[1])
# print(df.loc[2])

#print(df.loc[[0,2]]) ## for 2D array make double brac

df = pd.DataFrame(data,index=['day1','day2','day3','day4','day5'])
print(df.loc[['day1','day3','day5']])
