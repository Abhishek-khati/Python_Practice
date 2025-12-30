import pandas as pd
data={
    'Name': ['Alice', 'Bob', 'Charlie', 'David'],
    'Age': [24, 27, 22, 32],
    'City': ['New York', 'Los Angeles', 'Chicago', 'Houston']
}

df=pd.DataFrame(data)

print(df.iloc[:2,:2])#print(first two rows and nmae and age columns)
print(df.loc[df["Age"]>21])#print age greater than 21 students
print(df.loc[:,("Name","City")])#prints name and city colums and all rows data using loc