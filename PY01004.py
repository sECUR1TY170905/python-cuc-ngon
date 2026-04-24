import math


def snt(a):
    if a<2: return False
    for i in range(2,math.isqrt(a)+1,+1):
        if a%i==0: return False
    return True
def ucln(a,b):
    if b==0: return a
    else: return ucln(b,a%b)
def main():
    for i in range(0,int(input())):
        a=int(input())
        count=0
        for j in range(1,a):
            if ucln(a,j)==1: count+=1
        if snt(count): print("YES")
        else: print("NO")
if __name__=="__main__":
    main()
