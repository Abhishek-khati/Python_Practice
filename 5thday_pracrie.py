import pandas as pd 
import numpy as np

df=pd.DataFrame({
    "Name":["Ram","Shyam","Aman","Rita"],
    "Marks":[80,np.nan,90,np.nan],
    "City":["Delhi","Mumbai",np.nan,"Pune"]
})

print(df.isnull().mean()*100)# by this we can see the mising value spercentage 
print(df.isnull().sum())
df["Marks"].fillna(df["Marks"].mean(),inplace=True)
df.fillna({
    "Marks":df["Marks"].mean(),
    "City":"unknown"
    #so this depends on that we have to dropna or fill na on the basis of the msiing oercentage if the oercentage is aroun ten to  tenty hten fill na otherwise  dropna the emptty
},inplace=True)
print(df)

print(df.isnull().sum())
