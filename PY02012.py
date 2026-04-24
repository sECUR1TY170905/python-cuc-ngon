n,A=int(input()),list(map(int,input().split()))
while(len(A)<n):
    A.extend(map(int,input().split()))
chan=list()
le=list()
chanindex=0
leindex=0
res=[]
for i in range(len(A)):
    if A[i]%2==0:
        chan.append(A[i])
    else:
        le.append(A[i])
chan.sort()
le.sort(reverse=True)
for i in range(len(A)):
    if A[i]%2==0:
        res.append(chan[chanindex])
        chanindex+=1
    else:
        res.append(le[leindex])
        leindex += 1
print(*res)