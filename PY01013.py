import math

def gcd(a,b):
    if b==0: return a
    else: return gcd(b,a%b)
def prime(a):
    if a<2: return False
    else:
        for i in range(2,math.isqrt(a)+1):
            if a%i==0:
                return False
    return True
def main():
    for _ in range(int(input())):
        a,b=map(int,input().split())
        c=gcd(a,b)
        arr=[int(x) for x in str(c)]
        if(prime(sum(arr))): print('YES')
        else: print('NO')
if __name__ == '__main__':
    main()



