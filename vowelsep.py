words=['apple','car','pen','Umbrella']
vowel='aeiou'
vow=[]
for word in words:
    if word[0].lower() in vowel:
        vow.append(word)
print(vow)