n=int(input("enter the number:"))

if n<=1:
    print("not a prime number")
else:
    i=2
    while(i<n):
        if n%i==0:
            print("not a prime number")
            break
        i+=1
    else:
        print("prime number")

