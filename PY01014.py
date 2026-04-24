a,K,N=map(int,input().split())
check=False
bMin=int (a/K+1)*K-a
bMax=int (N/K)*K-a
for i in range(bMin,bMax+1,K):
    check=True
    print(i,end=" ")
if check==False: print(-1)
print()