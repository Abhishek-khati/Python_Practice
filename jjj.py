string=input("enter a string :").upper()

vowel=0
consonant=0
for i in string:
    if i in "AEIOU":
        vowel+=1
    elif i.isalpha:
        consonant+=1

dict={'vowel':vowel,'consonant':consonant}
print(dict)
