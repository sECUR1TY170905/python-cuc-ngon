n=int(input())
cnt=0
A=list(map(int,input().split()))
for i in range(len(A)-1):
    for j in range(i+1,len(A)):
        if i<j and A[i]>A[j]:
            cnt+=1
print(cnt)