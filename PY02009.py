for _ in range(int(input())):
    n=int(input())
    A=[]
    res=1001
    cnt=0
    check=[0]*1001
    for i in range(n):
        A.append(int(input()))
        check[A[i]]+=1
    for i in range(n):
        if check[A[i]] > cnt:
            cnt=check[A[i]]
            res=A[i]
        elif check[A[i]]==cnt:
            if res>A[i]:
                res=A[i]
    print(res)



