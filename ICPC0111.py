for _ in range(int(input())):
    n,d=map(int,input().split())
    list=input().split()
    print(*list[d:]+list[:d])
