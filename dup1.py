st="python is a programming language ,python is easy,im learning python"
words=st.split()
duplicate=[]
seen=[]
for char in words:
    if  char in seen :
        duplicate.append(char)
    else:
        seen.append(char)     
print(duplicate)