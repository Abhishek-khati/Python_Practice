import pandas as pd 
import numpy as np
data={
    "Students_id":[101,102,103,104,105,106,107,108],
    "Name":["Amit","Riya","Sohan","Neha","Aman","Riya","Amit","Kiran"],
    "City":["Delhi","Mumbai","Delhi","Pune","Delhi","Mumbai","Delhi","Pune"],
    "Marks":[85,78,90,np.nan,88,82,85,70]}

df=pd.DataFrame(data)
#step 1 firs twe  do data clean
print(df.isnull().sum())
df["Marks"] = df.groupby("City")["Marks"].transform(lambda x:x.fillna(x.mean()))
print(df.duplicated(["Name","City"]))
print(df.drop_duplicates(["Name","City"]))

#----------------------
print(df.groupby("City")["Marks"].mean().sort_values(ascending=False))
print(df[df["Marks"]>=80].value_counts().sum())
print(df["City"].value_counts())
print(df["City"].value_counts(normalize=True)*100)
print(df.groupby("City").agg(Count=("City","count"),Percentage=("City",lambda x:x.count()/len(df)*100)))