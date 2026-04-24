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
        cnt=0
        for i in range(2,s-6):
            if prime[i]==0 and prime[i+2]==0 and prime[i+6]==0:
                cnt+=1
            if prime[i]==0 and prime[i+4]==0 and prime[i+6]==0:
                cnt+=1
        print(cnt)
if __name__=="__main__":
    main()