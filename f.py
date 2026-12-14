def factorial(n):
    if(n<0):
        print("negative factorial is not defined")
        return None
    else:
        fact=1
        for i in range(1,n+1):
            fact=fact*i
        return fact
