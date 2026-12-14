l=[1,22,33,68,78,98,67,98]
second_largest=float('-inf')
largest=l[0]
for i in l:
    if i>largest:
        second_largest=largest
        largest=i
    elif i>second_largest and i!=largest:
        second_largest=i
print(second_largest)