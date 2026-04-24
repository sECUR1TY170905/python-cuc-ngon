import math
val=10**18
uocsnt=[0]*val
def sangsnt():
    for i in range(2,int(math.sqrt(val))):
        if uocsnt[i]==0:
            for j in range(i*i,val,i):
                if uocsnt[j]==0:
                    uocsnt[j]=i
    for i in range(2,val):
        if uocsnt[i]==0:
            uocsnt[i]=i
def main():
    while True:
        l,r=map(int,input().split())
        n=int(input())
        if input()==-1: break
        count=0
        for i in range(l,r+1):
            if uocsnt[i]<2 or uocsnt[i]>10:
                count+=1
        print(count)
if __name__=="__main__":
    main()
