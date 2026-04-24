for _ in range(int(input())):
    n,b=map(int,input().split())
    res=""
    ascii=ord('A')
    while n!=0:
        du=n%b
        if du >=10:
            res+=chr(ascii+du-10)
        else:
            res+=str(du)
        n//=b
    print(res[::-1])
