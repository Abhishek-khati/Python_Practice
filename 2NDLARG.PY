numbers=[4,6,3,9,3,12]
numbers=list(set(numbers))
l=numbers[0]
large=l
for i in numbers:
    
    if i>large:
        large=i  # First largest
for j in numbers:
  if j>l and j< large:  #Second largest
    l=j
print(large)
print (l,"second largest")
