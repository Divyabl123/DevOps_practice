numbers=[1,2,3,4,6,7]
n=[]
for i in range(1,8):
    if i not in numbers:
        n.append(i)
print(n)
