a3_102416000import numpy as np
import pandas as pd

#1
df = pd.DataFrame({
    "Tid":[1,2,3,4,5,6,7,8,9,10],
    "Refund":["Yes","No","No","Yes","No","No","Yes","No","No","No"],
    "Marital Status":["Single","Married","Single","Married","Divorced","Married","Divorced","Single","Married","Single"],
    "Taxable Income":["125K","100K","70K","120K","95K","60K","220K","85K","75K","90K"],
    "Cheat":["No","No","No","No","Yes","No","No","Yes","No","Yes"]
})

# 2
print(df.loc[[0,4,7,8]])

#3
print(df.loc[3:7])
print(df.iloc[4:9,2:5])
print(df.iloc[:,1:4])


#4
iris = pd.read_csv("Iris.csv")
print(iris.head())

#5
print(iris.drop(index=4).drop(iris.columns[3], axis=1))

#6
emp = pd.DataFrame({
    "Employee_ID":[101,102,103,104,105],
    "Name":["Alice","Bob","Charlie","Diana","Edward"],
    "Department":["HR","IT","IT","Marketing","Sales"],
    "Age":[29,34,41,28,38],
    "Salary":[50000,70000,65000,55000,60000],
    "Years_of_Experience":[4,8,10,3,12],
    "Joining_Date":["2020-03-15","2017-07-19","2013-06-01","2021-02-10","2010-11-25"],
    "Gender":["Female","Male","Male","Female","Male"],
    "Bonus":[5000,7000,6000,4500,5000],
    "Rating":[4.5,4.0,3.8,4.7,3.5]
})

print(emp.shape)
emp.info()
print(emp.describe())
print(emp.head())
print(emp.tail(3))

print(emp["Salary"].mean())
print(emp["Bonus"].sum())
print(emp["Age"].min())
print(emp["Rating"].max())

print(emp.sort_values("Salary", ascending=False))

emp["Performance"] = np.where(emp["Rating"]>=4.5,"Excellent",np.where(emp["Rating"]>=4.0,"Good","Average"))
print(emp.isnull().sum())

emp.rename(columns={"Employee_ID":"ID"}, inplace=True)

print(emp[emp["Years_of_Experience"]>5])
print(emp[emp["Department"]=="IT"])

emp["Tax"] = emp["Salary"]*0.10
emp.to_csv("employees_modified.csv", index=False)
