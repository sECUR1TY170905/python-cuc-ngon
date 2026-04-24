n=10**7+1
prime=[0]*n
def sangsnt():
    prime[0]=prime[1]=1
    for i in range(2,10000):
        if prime[i]==0:
            for j in range(i*i,n,i):
                prime[j]=1
def check(s):
    tmp=str(s)
    sum=0
    for i in tmp:
        if prime[int(i)]==1:
            return False
        sum+=int(i)
    if prime[sum]==1:
        return False
    return True
def main():
    sangsnt()
    for _ in range(int(input())):
        s=int(input())
        tmp=str(s)
        rev_s=int(tmp[::-1])
        if prime[s]==0 and prime[rev_s]==0 and check(s) is True:
            print("Yes")
        else:
            print("No")
if __name__=="__main__":
    main()