import pandas as pd 
import numpy as np
data={"Order_id":[1,2,3,4,5,6,7,8],
      "City":["Delhi","Mumbai","Delhi","Pune","Delhi","Mumbai","Pune","Delhi"],
      "Product":["Laptop","Mobile","Mobile","Laptop","Tablet","Mobile","Tablet","Laptop"],
      "Sales":[55000,20000,22000,np.nan,30000,18000,25000,60000]}
df=pd.DataFrame(data)
# which city total sales id highest
print(df.size())
print(df.groupby("City")["Sales"].sum().sort_values(ascending=False))
# which product have highest average slaes
print(df.groupby("Product")["Sales"].mean().sort_values(ascending=False))
# which city should be focusd for more benefit
print(df.groupby("City")["Sales"].sum().sort_values(ascending=False))
print(df.groupby("City")['Product'].count())
# give city wise max sale
print(df.groupby("City")["Sales"].max())
#Here we can see by this data delhi has highest sale and max prouct need, so focusing on delhi sales will be more  benefit for us that doesnt means hat focusing on only but we will focus on all of them but the delhi more
# also we can see that the product which is demanded more we increase its supply for  no shortage in future and we can also sse the city wise max sales  which is of delhi 60000 which is increadible
#inshort we will focus on delhi more so it will help us in increaisng profit
#by this practice set i build my understanding the data insights and how to explain this to a non tech engener so for max profit  effectively and effeciently so this is my  working today......

