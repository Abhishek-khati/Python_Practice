import pandas as pd
data={
    "Name":["Ram","Shyam","Aman"],
    "Marks":[60,75,90],
    "City":["Delhi","Mumbai","Kolkata"]
    }
df=pd.DataFrame(data)
print(df)
print(df.head())
print(df.tail())
print(df.shape)# gives the dimension shape
print(df.columns)#gives output  as nmae city marks and dtype of al like here object
print(df["Marks"])#prints marks
print(df[["Name","City"]])#prints name city
print(df["Marks"].dtype) #Gives datatye of the column

print(df.loc[df["Marks"]>80])
print(df.loc[(df["City"]=="Delhi") & (df["Marks"]>80)])
# format for loc df.loc[row_label,column_name]
# format for iloc df.iloc[row_number,column_number]
print(df.iloc[:1,:2])
print(df.iloc[:,:3])
#loc is end included and iloc is end excluded

