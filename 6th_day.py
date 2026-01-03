import numpy as np 
import pandas as pd

data={
    "Name":["Amit","Riya","Amit","Sohan","Neha","Riya","Amit"],
    "City":["Delhi","Mumbai","Delhi","Delhi","Mumbai","Pune","Pune"],
    "Marks":[85,78,85,90,78,np.nan,85]
}
df=pd.DataFrame(data)
print(df["City"].value_counts(normalize=True)*100)
df["Marks"].fillna(df["Marks"].mean(),inplace=True)
print(df)
df["Marks"]=df.groupby("City")["Marks"].transform(lambda x:x.fillna(x.mean()))
print(df)
print(df.value_counts(["City","Name"]))# used in tracking fraud detection and duplicate users and attandance analysis
print(df.groupby("City")["Marks"].mean().sort_values(ascending=False))
print(df[df["Marks"]>80].groupby("City")["Marks"].mean())
df["Status"]=df["Marks"].apply(lambda x: "Good " if x >=80 else "Average")
print(df["Status"])
print(df)