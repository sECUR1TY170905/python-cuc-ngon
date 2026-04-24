def snt(a):
    if a<2:
        return False
    for i in range(2,int(a**0.5)+1):
        if a%i==0:
            return False
    return True
def main():
    n,m=map(int,input().split())
    A=[]
    for i in range(n):
        row=list(map(int,input().split()))
        for j in range(len(row)):
            if snt(row[j]):
                row[j]=1
            else:
                row[j]=0
        A.append(row)
    for i in range(n):
        print(*A[i])
if __name__=="__main__":
    main()

