import pandas as pd

data={
    "Name":["Alice","Bob","Charlie","David","Eva"],
    "Age":[24,None,22,None,29],
    "City":["New York","Los Angeles",None,"Houston",None]
}

df = pd.DataFrame(data)
# print(df)

##find rows with misssing values
# print(df[df.isnull().any(axis=1)])
##axis=1 means column of Dataframe
##axis=0 means row of Dataframe
