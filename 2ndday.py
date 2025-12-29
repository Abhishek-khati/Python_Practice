import numpy as np
sales=np.array([
    [2500,3000,4000],
    [1500,2000,2500],   
    [1300,1400,1900]
])

total_sales_per_person=np.sum(sales,axis=1)
print("Total sales per person:",total_sales_per_person)
highest_sale_per_person=np.max(sales,axis=0)
print("Highest sale per product:",highest_sale_per_person)
c=sales.flatten()
print(c[:4]," first four values using flatten")