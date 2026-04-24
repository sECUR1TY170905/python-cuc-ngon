import math
uoc=[0]*2000001
def sangsnt():
    for i in range(2,int(math.sqrt(2000001))):
        if uoc[i]==0:
            for j in range(i*i,2000001,i):
                if uoc[j]==0:
                    uoc[j]=i
    for i in range(2,2000001):
        if uoc[i]==0:
            uoc[i]=i
def main():
    sum=0
    sangsnt()
    for _ in range(int(input())):
        n=int(input())
        while(n>1):
            sum+=uoc[n]
            n//=uoc[n]
    print(sum)
if __name__=="__main__":
    main()