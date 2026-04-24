ke={}
n=int(input())
dinh1=0
dinh2=0
for _ in range(n-1):
    u,v=map(int,input().split())
    ke[u]=ke.get(u,0)+1
    ke[v]=ke.get(v,0)+1
for k in ke.keys():
    if ke[k]==n-1:
        dinh1+=1
    if ke[k]==1:
        dinh2+=1
if dinh1==1 and dinh2==n-1:
    print("Yes")
else:
    print("No")
