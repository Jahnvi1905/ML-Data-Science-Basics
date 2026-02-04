##What is Data Frame : 
##ANS : A data frame in pandas is a 2D Data structure like a 2D array or table with rows and columns 

import pandas as pd
# df = pd.DataFrame({'Name' : ['joah','jimmy','jahnvi','ruchi'],
#                    'Age' : [25,76,56,45],
#                    'Gender': [ 'Male' ,'female','female','female']}) # tabular format data in ML called dataframe

# print(df)

## change the serial number
##1)10,20
# df = pd.DataFrame({'Name' : ['joah','jimmy','jahnvi','ruchi'],
#                    'Age' : [25,76,56,45],
#                    'Gender': [ 'Male' ,'female','female','female']},
#                    index = [10,20,30,40]) # tabular format data in ML called dataframe

# print(df)

##2) A,B,C, D
# df = pd.DataFrame({'Name' : ['joah','jimmy','jahnvi','ruchi'],
#                    'Age' : [25,76,56,45],
#                    'Gender': [ 'Male' ,'female','female','female']},
#                    index = ['A','B','C','D']) # tabular format data in ML called dataframe

# print(df)

##3) no index
df = pd.DataFrame({'Name' : ['joah','jimmy','jahnvi','ruchi'],
                   'Age' : [25,76,56,45],
                   'Gender': [ 'Male' ,'female','female','female']},
                  ) # tabular format data in ML called dataframe

print(df.to_string(index=False)) ## take table in string formate


