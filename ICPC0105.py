for _ in range(int(input())):
    s=input()
    res=0
    num=0
    for i in range(len(s)):
        res = max(res, num)
        if s[i].isalpha():
            num=0
        else:
            num=num*10+int(s[i])
    print(res)