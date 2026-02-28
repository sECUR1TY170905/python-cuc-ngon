import math

for _ in range(int(input())):
    res='1'
    n=int(input())
    for i in range(2,math.isqrt(n)+1,1):
        if(n%i==0):
            count=0
            while(n%i==0):
                n/=i
                count+=1
            res+=" * "+str(i)+'^'+str(count)
    if  n!=1:
        res+=" * "+str(int(n))+"^1"
    print(res)