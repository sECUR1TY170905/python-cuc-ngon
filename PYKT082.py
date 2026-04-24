for _ in range(int(input())):
    band=[0.0]*3 + [2.5]*2 + [3.0]*2 + [3.5]*3 + [4.0]*3 + [4.5]*3 + \
       [5.0]*4 + [5.5]*3 + [6.0]*4 + [6.5]*3 + [7.0]*3 + [7.5]*2 + \
       [8.0]*2 + [8.5]*2 + [9.0]*2
    r,l,s,w=map(float,input().split())
    read=band[int(r)-1]
    lis=band[int(l)-1]
    overall=(read+lis+s+w)/4
    le=overall-int(overall)
    res=int(overall)
    if le>0:
        if le < 0.25 :
            res=float(res)
        elif le<0.75:
            res+=0.5
        else:
            res+=1
    print(float(res))
