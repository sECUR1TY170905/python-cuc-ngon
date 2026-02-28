for _ in range(int(input())):
    n,x,m = map(float,input().split())
    res=1
    for i in range(1000000):
       res = n * (1 + x/100)**i
       if res>=m:
           print(i)
           break