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
df["Marks"].fillna(df["Marks"].mean(),inplace=True)
df["City"].fillna("Ubknown",inplace=True)
# or fillna togethre etc
df.fillna({
    "Marks":df["Marks"].mean(),
    "City":"unknown"
},inplace=True)
print(df)
print(df.isnull().sum())