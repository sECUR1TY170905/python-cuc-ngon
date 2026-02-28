for _ in range(int(input())):
    a=input()
    res=""
    count=1
    if len(a)==1:
        res+='1'+a
    for i in range(len(a)-1):
        if a[i]==a[i+1]:
            count+=1
        else:
            res+=str(count)+a[i]
            count=1
        if i == len(a) - 2:
            res += str(count) + a[i + 1]
    print(res)