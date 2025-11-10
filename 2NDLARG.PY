numbers=[4,6,3,7,3,8]
numbers=list(set(numbers))
large=numbers[0]
for i in numbers:
    
    if i>large:
        large=i-1
print(large)
