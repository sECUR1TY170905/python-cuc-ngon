for _ in range(int(input())):
    check=True
    s1=input()
    s2=s1[::-1]
    for i in range(1,len(s2)):
        if(abs(ord(s1[i])-ord(s1[i-1]))!=abs(ord(s2[i])-ord(s2[i-1]))):
            check=False
    if check==True: print("YES")
    else: print("NO")