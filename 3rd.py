import pandas as pd
data={
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [24, 27, 22, 32],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
}

df=pd.DataFrame(data)

print(df.iloc[:2,:2])#Print(first two rows and nmae and age columns)
print(df.loc[df["Age"]>21])#Print age greater than 21 students
print(df.loc[:,("Name","City")])#Prints name and city colums and all rows data using loc
