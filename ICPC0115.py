import math

for _ in range(int(input())):
    n=input()
    res=0
    for i in n:
        res+=math.factorial(int(i))
    if res==int(n):
        print("Yes")
    else:
        print("No")