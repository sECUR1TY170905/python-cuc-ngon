import math
for _ in range(int(input())):
    n=int(input())
    total=0
    for i in range(2,int(math.sqrt(2*n))+1):
        if 2*n%i==0 and ((2*n)/i-i+1)%2==0:
            total+=1
    print(total)