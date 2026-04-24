for _ in range(int(input())):
    s=input()
    num=0
    res=10**20
    for i in range(len(s)):
        if s[i].isalpha():
            if s[i-1].isdigit() and i!=0:
                res=min(res,num)
            num = 0
        else:
            num=num*10+int(s[i])
    print(res)
