n=int(input())
A=list(map(int,input().split()))
tb=0
for i in range(len(A)):
    tb+=A[i]
tb//=len(A)
minstep=0
tmp=10000
minval=0
for i in range(len(A)):
    if A[i]>tb:
        change=A[i]-tb
    else:
        change=tb-A[i]
    if change<tmp:
        tmp=change
        minval=A[i]
for i in range(len(A)):
    if A[i]>=minval:
        change=A[i]-minval
    else:
        change=minval-A[i]
    minstep +=change
print(f"{minstep} {minval}")