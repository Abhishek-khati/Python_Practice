import pandas as pd 
import numpy as np
data={
    "Students_id":[101,102,103,104,105,106,107,108],
    "Name":["Amit","Riya","Sohan","Neha","Aman","Riya","Amit","Kiran"],
    "City":["Delhi","Mumbai","Delhi","Pune","Delhi","Mumbai","Delhi","Pune"],
    "Marks":[85,78,90,np.nan,88,82,85,70]}

df=pd.DataFrame(data)
#step 1 firs twe  do data clean
print(df.isnull().sum())#here first we chack whech a row is empty or null and telll teh summ of all the emoty cells
df["Marks"] = df.groupby("City")["Marks"].transform(lambda x:x.fillna(x.mean()))# then we find that marks have some empty places than we fill it
print(df.duplicated(["Name","City"]))#then w check  combination of name  and city have duplicacy then we find it by this 
print(df.drop_duplicates(["Name","City"]))# then we drop the duplicates of their combination

#----------------------
print(df.groupby("City")["Marks"].mean().sort_values(ascending=False))# here we see the top  scorers average in the descending prder
print(df[df["Marks"]>=80].value_counts().sum())# here we see that the students are how many which have marks greater than or equla to 80
print(df["City"].value_counts())# here we can see that the no of cities, means how many times a city repeated and how many times in the data
print(df["City"].value_counts(normalize=True)*100)# here we can see the average of the cities wise are present in the data 

print(df.groupby("City").agg(Count=("City","count"),Percentage=("City",lambda x:x.count()/len(df)*100)))# the things which we have do inthe upper two rows  the same thing we  have done int his line so this works  sis done in one line here only 
