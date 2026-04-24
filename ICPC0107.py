for _ in range(int(input())):
    p,q=map(int,input().split())
    if p>q:
        p,q=q,p
    sp=str(p)
    sq=str(q)
    X1=input()
    X2=input()
    X1_min=X1.replace(sq,sp)
    X2_min=X2.replace(sq,sp)
    summin=int(X1_min)+int(X2_min)
    X1_max=X1.replace(sp, sq)
    X2_max=X2.replace(sp, sq)
    summax =int(X1_max) + int(X2_max)
    print(f"{summin} {summax}")