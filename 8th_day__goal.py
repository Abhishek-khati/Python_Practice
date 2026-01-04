import pandas as pd 
import numpy as np
data={"Order_id":[1,2,3,4,5,6,7,8],
      "City":["Delhi","Mumbai","Delhi","Pune","Delhi","Mumbai","Pune","Delhi"],
      "Product":["Laptop","Mobile","Mobile","Laptop","Tablet","Mobile","Tablet","Laptop"],
      "Sales":[55000,20000,22000,np.nan,30000,18000,25000,60000]}
df=pd.DataFrame(data)
print(df.isnull().sum())#identifying missing sales
df["Sales"]=df.groupby("Product")["Sales"].transform(lambda x:x.fillna(x.mean()))#filling the missing value of sales
print(df)
print(df.duplicated())# nwow  checking that if there is  any missing value
#q1l sales city wise
print(df.groupby("City")["Sales"].sum())
#q2 product wise sales average
print(df.groupby("Product")["Sales"].mean())
#q3 top selling products
print(df.groupby("Product")["Sales"].sum().sort_values(ascending=False))
#q4 city+product with highest sales
print(df.groupby(["City","Product"])["Sales"].sum())

df["Sales_level"]=df["Sales"].apply(lambda x: "High" if x>=50000 else("Medium" if x>=30000 else "Low"))

print(df)# no here we can easily seethat we have added a sales alevel column in th eoriginal data on the based of sales
