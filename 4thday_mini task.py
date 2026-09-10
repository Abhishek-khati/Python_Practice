import pandas as pd
data={
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Hannah"],
    "Marks": [85, 92, 78, 90, 88, 76, 95, 89],
    "City": ["New York", "Los Angeles", "New York", "Chicago", "Los Angeles", "Chicago", "New York", "Chicago"]

}
df=pd.DataFrame(data)
print(df.sort_values("Marks",ascending=False))# in ti s sort the values by marks in decending order
print(df.groupby("City")["Marks"].mean())#in this we group cities and found their mean
print(df.groupby("City")["Marks"].max())
# groupby by is method which splits the data into  group and pwerform aggregation functon or calculations o neach group
