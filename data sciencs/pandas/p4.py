import pandas as pd

data = {
    "Name" : ["Prem","Purvik","Jay","Jainam","Jahnvi","Ruchi"],
    "Age"  : [20,19,22,21,19,18],
    "City" : ["Godhra","Vadodara","Baroda","Sama","Fatehgunj","Waghodiya"],
    "Score" : [85,87,67,98,45,67]
}

df = pd.DataFrame(data)
# print(df)
# print(df.head()) ##First 5 record print

# print(df.tail()) ##last 5 record print

##1)print first 3 and 2)last 2 records and 3)show only name and city columns and 4)find avg age

# print(df.head(3))
# print(df.tail(2))
# print(df[["Name","City"]])
# print(df["Age"].mean()) ##4) print average of age

##Find records where age is greater than 20
#print(df[df["Age"] > 20]) # return record where age is greater than 20
##or
#print(df["Age"] >=20) # return true or false

# print(df[df["City"].isin(["Godhra","Baroda"])]) # return record where city is Godhra or Baroda

# print(df.sort_values("Age"))  #sort the dataframe by edge column in ascending order

##Sort data by score in descending order
# print(df.sort_values("Score",ascending=False))

# print(df.sort_values('age',ascending=False))#sort all records by age in descending order

# print(df.sort_values("score",ascending=False))#print top 3 records with highest score
df["passed"]=df["Score"]<=90
print(df)#print new column with true or false value where score is greater than or equal to 90