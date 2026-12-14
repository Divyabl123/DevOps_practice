n=[10,20,25,45,67]
n1=[23,34,25,45,67]
result=[]
for i in n:
    for j in n1:
        if i==j:
            result.append(i)
print(result)