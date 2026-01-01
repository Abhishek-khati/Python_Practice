import pandas as pd 
import numpy as np

df=pd.DataFrame({
    "Name":["Ram","Shyam","Aman","Rita"],
    "Marks":[80,np.nan,90,np.nan],
    "City":["Delhi","Mumbai",np.nan,"Pune"]
})

print(df.isnull())
print(df.isnull().sum())

#handke missing values
df["Marks"].fillna(df["Marks"].mean(),inplace=True)#filling null valueso of marks with the mean of th emarks  and permanently doing it
df["City"].fillna("Ubknown",inplace=True)# filling null values of the city with unknwn
# or fillna togethre etc
df.fillna({
    "Marks":df["Marks"].mean(),
    "City":"unknown"
},inplace=True) # here or we can fill dofferent coluns together so this i sthe way

print(df)

print(df.isnull().sum())
