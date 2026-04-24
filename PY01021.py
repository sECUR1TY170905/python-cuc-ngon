for _ in range(int(input())):
    s=input()
    sum=0
    arr=list()
    res=""
    for i in s:
        if i.isdigit():
            sum+=int(i)
        else:
            arr.append(i)
    arr.sort()
    for i in arr:
        res+=i
    print(res+str(sum))
