def even(n):
    result=[]
    for num in n:
        if (num%2==0):
            result.append(num)
    return result
n=[1,2,3,4,5,6]
print(even(n))
