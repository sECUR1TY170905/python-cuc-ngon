while(True):
    A=list(map(int,input().split()))
    if A[0]==A[1]==A[2]==A[3]==0: break
    cnt=0
    B=list(A)
    while not (A[0] == A[1] == A[2] == A[3]):
        for i in range(len(A)):
            if i!=3:
                A[i]=abs(B[i]-B[i+1])
            else:
                A[i]=abs(B[i]-B[0])
        cnt+=1

        B=list(A)
    print(cnt)