dup=[1,2,3,3,5,5,6,6,7,9,9]
num=[]
for char in dup:
    if char  not in num:
        num.append(char)
print(num)