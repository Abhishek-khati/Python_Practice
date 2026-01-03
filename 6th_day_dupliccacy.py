import numpy as np 
import pandas as pd

data={
    "Name":["Amit","Riya","Amit","Sohan","Neha","Riya","Amit"],
    "City":["Delhi","Mumbai","Delhi","Delhi","Mumbai","Pune","Pune"],
    "Marks":[85,78,85,90,78,np.nan,85]
}
df=pd.DataFrame(data)
print(df.duplicated().sum())
print(df.duplicated())
df.drop_duplicates(inplace=True)
print(df)

print(df["City"].value_counts())
print(df["City"].value_counts(normalize=True)*100)
print(df.groupby("City")["Marks"].mean())
print(df["City"].unique())# ives the city name s uniquely

print(df.nunique())no of unique items in the df all of the unique nams
