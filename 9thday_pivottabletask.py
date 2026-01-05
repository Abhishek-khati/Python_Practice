import pandas as pd 
import numpy as np
data={"Order_id":[1,2,3,4,5,6,7,8],
      "City":["Delhi","Mumbai","Delhi","Pune","Delhi","Mumbai","Pune","Delhi"],
      "Product":["Laptop","Mobile","Mobile","Laptop","Tablet","Mobile","Tablet","Laptop"],
      "Sales":[55000,20000,22000,np.nan,30000,18000,25000,60000]}
df=pd.DataFrame(data)

print(df.isnull().sum())
df["Sales"]=df.groupby("City")["Sales"].transform(lambda x: x.fillna(x.mean()))
pivot=pd.pivot_table(
    df,
    values="Sales",
    index="City",
    columns="Product",
    aggfunc="sum")
print(pivot)
city_wise_average=pd.pivot_table(
                df,
                values="Sales",
                index="City",
                aggfunc="mean")
print(city_wise_average)
df["Level"]=df["Sales"].apply(lambda x: "High" if x>=50000 else("Medium" if x>=30000 else "Low"))
print(df)
print(df["Level"].value_counts())
print(df["Product"].value_counts())
print(df.groupby("Product")["Sales"].sum())