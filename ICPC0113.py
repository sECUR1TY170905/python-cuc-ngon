n=10**6+1
prime=[0]*n
def sangsnt():
    for i in range(2,1000):
        if prime[i]==0:
            for j in range(i*i,n,i):
                prime[j]=1
def main():
    sangsnt()
    for _ in range(int(input())):
        s=int(input())
        res=list()
        used=[False]*s
        for i in range(2,s):
            if prime[i]==0:
                tmp=str(i)
                rev_tmp=tmp[::-1]
                r1=int(tmp)
                r2=int(rev_tmp)
                if r1!=r2 and r2<s and used[r1] is False and prime[r2]==0:
                    used[r1]=True
                    used[r2]=True
                    print(f"{r1} {r2}",end=" ")
        print()
if __name__=="__main__":
    main()