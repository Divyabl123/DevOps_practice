name=input("enter the name :")
count=0
for char in name:
    if char in "aeiou":
        count+=1
print(f"the number of vowels in string is {count}")

