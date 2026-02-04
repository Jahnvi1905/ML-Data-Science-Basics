import pandas as pd

data = {
    "Department" :["HR","IT","IT","Finance","HR","Marketing"],
    "Employee" : ["Prem","Purvik","Jay","Jainam","Jahnvi","Ruchi"],
    "Salary" : [50000,60000,55000,70000,52000,45000]

}

df=pd.DataFrame(data)
# print(df)
#print only salary column
# print(df["Salary"])
#print avg salary
# print(df["Salary"].mean())
#avg salary in each department
# print(df.groupby("Department")["Salary"].mean())
#maximum salary in IT department
print(df[df["Department"]=="IT"]["Salary"].max())

##Number of employee in finance department
print(len(df[df["Department"]=="Finance"]))
##
print(df[df["Department"]=="Finance"]["Employee"].count())
