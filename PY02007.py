cnt=10
res=set()
A=[]
while cnt!=0:
    tmp=list(map(int,input().split()))
    cnt-=len(tmp)
    for i in range(len(tmp)):
        A.append(tmp[i])
for i in range(len(A)):

    res.add(A[i]%42)
print(len(res))