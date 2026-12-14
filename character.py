name="python is programming"
words=list(name)
count={}
for char in words:
    if char in count:
        count[char]+=1
    else:
        count[char]=1
for char,frequency in count.items():
    print(char,":",frequency)

