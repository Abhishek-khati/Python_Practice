import pandas as pd 
import numpy as np
data={"Order_id":[1,2,3,4,5,6,7,8],
      "City":["Delhi","Mumbai","Delhi","Pune","Delhi","Mumbai","Pune","Delhi"],
      "Product":["Laptop","Mobile","Mobile","Laptop","Tablet","Mobile","Tablet","Laptop"],
      "Sales":[55000,20000,22000,np.nan,30000,18000,25000,60000]}
df=pd.DataFrame(data)
# which city total sales id highrst
print(df.groupby("City")["Sales"].sum().sort_values(ascending=False))
# which product have highest average slaes
print(df.groupby("Product")["Sales"].mean().sort_values(ascending=False))
# which city should be focusd for more benefit
print(df.groupby("City")["Sales"].sum().sort_values(ascending=False))
print(df.groupby("City")['Product'].count())
# giv ecity wise max sale
print(df.groupby("City")["Sales"].max())
