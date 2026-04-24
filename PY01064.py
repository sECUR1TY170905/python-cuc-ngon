def tamphan(a):
    res=''
    if a==0: return '0'
    while a>0:
        du=a%3
        a//=3
        res+=str(du)
    return res[::-1]
def main():
    for _ in range(int(input())):
        n=int(input())
        for i in range(n+1):
            res=tamphan(i)
            cnt=res.count('2')
            if cnt>=len(res)/2:
                print(res,end=' ')
        print()
if __name__=="__main__":
    main()