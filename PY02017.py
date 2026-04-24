for _ in range(int(input())):
    check=[0]*1000000
    n,A=int(input()),list(map(int,input().split()))
    for i in range(len(A)):
        check[A[i]]+=1
    for i in range(len(A)):
        if check[A[i]]%2!=0:
            print(A[i])
            check[A[i]]=0