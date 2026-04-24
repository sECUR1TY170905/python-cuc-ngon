def gcd(a,b):
    if b==0: return a
    return gcd(b,a%b)
def main():
    n,k=map(int,input().split())
    min=pow(10,k-1)
    max=pow(10,k)
    count=0
    for i in range(min,max):
        if gcd(n,i)==1:
            count+=1
            print(i,end=' ')
            if count==10:
                print()
                count=0
if __name__=="__main__":
    main()