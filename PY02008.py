prime=[0]*10001
l1=[]
def sangsnt():
    prime[0]=prime[1]=1
    for i in range(int(10000**0.5)):
        if prime[i]==0:
            for j in range(i*i,10001,i):
                prime[j]=1
    for i in range(10001):
        if prime[i]==0:
            l1.append(i)
def main():
    sangsnt()
    n,x=map(int,input().split())
    res=list()
    res.append(x)
    for i in range(n):
        res.append(res[i]+l1[i])
    print(*res)
if __name__=="__main__":
    main()