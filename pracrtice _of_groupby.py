import pandas as pd
data={
    "Name": ["Alice", "Bob", "Charlie", "David", "Eva", "Frank", "Grace", "Hannah"],
    "Marks": [85, 92, 78, 90, 88, 76, 95, 89],
    "City": ["New York", "Los Angeles", "New York", "Chicago", "Los Angeles", "Chicago", "New York", "Chicago"]

}
df=pd.DataFrame(data)
##_____-Level1------
print(df.groupby("City")["Marks"].mean())# this will do the city groupby and do the average meaon of the marks of the particular city
print(df.groupby("City")["Name"].count())#this ocunt the city wise tottal students
print(df.groupby("City")["Marks"].max())#this will tell the max marks of each city
#890----
#-----Level2_____
print(df[df["Marks"]>75].groupby("City")["Marks"].mean()) #this will tell teh eman avearge of the marks of th eeach city and for marks which are greater than 75
print(df.groupby("City")["Marks"].agg([min,max])) #this will group the city and telll teh min and max marks of the each city
print(df.groupby("City")["Marks"].sum())
#this wil tell teh sum of the marks of the each cities
#------

#----Level3-----
print(df.loc[df.groupby("City")["Marks"].idxmax()])## this will first group teh city and acc to marks tell the index of the max marks in each city to the loc then loc iwll give whole row deil to us
#kaunsi city ka average marks sabse jyada hai?
#print(df.loc[df.groupby("City")["Marks"].idxmax()].max())
city_avg=df.groupby("City")["Marks"].mean()# here  first we do the mean of marks of each city then find idxmax of the  marks because we dont need to check the max mark sbut we have to  find the city which has marks so w e do her eidx max  if we do max then will it iwll tell teh max mean of the city among cities and here if we wite idxmax then it will give the index to the loc and then loc telll the valeut to the user ot check
print(city_avg.idxmax())