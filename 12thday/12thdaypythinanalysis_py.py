import pandas  as pd 
import numpy as np
df=pd.read_csv("D:\\retail_sales_dataset.csv")
print(df.head()   )#  Checking the heading o f the columns

print(df.isnull().sum()  ) #  checking if rhere is any empty rows clonumns
print(df.groupby("Gender")["Total Amount"].sum())# checking the total amont of the  the profit gained the by gender which gender amke our max profit
print(pd.pivot_table(
    df,
    values="Total Amount",
    index="Product Category",
    columns="Gender",
    aggfunc="sum"
))#  product category and gender chart which makes how much profit
print(df.groupby("Product Category")["Total Amount"].sum().idxmax())# which product category make the maximum profit by the  day
print(df.groupby(pd.cut(df["Age"],[18,30,45,60,80]))["Total Amount"].sum().sort_values(ascending=False))
print(pd.pivot_table(
    df,
    values="Total Amount",
    index=pd.cut(df["Age"],[18,30,45,60,80]),
    columns="Product Category",
    aggfunc="sum"
))# this will give us a pivot t able presentation for understanding a chart in which we can see which age group in which  product contributed how much and it will help on undertanding the  data 

# so in short we cans ee that female agegroup have contribtued more in beauty and clothing and male age group contibute more in electrnoics  so fpor increasing the maximum profit it will help us lke if age group of 18 to any any age group contributed more provide them a schem ike providing them gifts fo rhtat particula r age group otr etc gif it wikll help to gt more reach similary ike for age group +product vice versa to increase profit and focus ontha tparticula r goup to reach more so it eilll be helpful to nderstand theri patterns ......so in short focusing on their agegroup  and gender and product combiation and providing them schemes will increase product slaes profit and  effectively and effeciently for the future profit that why i s   am here and now  i can say that i can analsye data and extract meaningful inssights fro m raw data for the product saels effectively and effecirmtly
