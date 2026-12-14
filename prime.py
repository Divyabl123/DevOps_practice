def prime(n):
    if(n%1==0 and n%n==0):
        print("prime")
    else:
        print("not a prime")
            
print(prime(6))