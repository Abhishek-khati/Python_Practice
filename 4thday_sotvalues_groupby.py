import pandas as pd
data={
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Hannah"],
    "Marks": [85, 92, 78, 90, 88, 76, 95, 89],
    "City": ["New York", "Los Angeles", "New York", "Chicago", "Los Angeles", "Chicago", "New York", "Chicago"]

}
df=pd.DataFrame(data)
print(df.sort_values("Marks"))#this will sort the marks in ascending orfer by default
print(df.sort_values("Marks",ascending=False))# this will sort the values in descending order
print(df.sort_values(["City","Marks"]))#this will sort the vlaues by city and marks 
df.sort_values("Marks",inplace=True,ascending =False)# this will permanently sort the values in descing ordrer marks
print(df)
print(df.groupby("City")["Marks"].mean())# so this will group the same nam ecity together and calculates their mean of marks and shoe
print(df[df["Marks"]>80].groupby("City")["Marks"].mean())
# in this group which is a advance tyope in this we do first we clean the data which has marks greater than 80  an dhten group by eith the city name s and do their mean of the data