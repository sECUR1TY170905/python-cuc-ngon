import re
def cmp(a):
    return (-a[1],a[0])
def main():
    n=int(input())
    A=[]
    dict = {}
    for i in range(n):
        s=input()
        s=re.sub(r"[^A-Za-z0-9]"," ",s)
        l1=list(s.lower().split())
        for i in l1:
            dict[i]=dict.get(i,0)+1
    A=list(dict.items())
    A.sort(key=cmp)
    for i in A:
        print(f"{i[0]} {i[1]}")
if __name__=="__main__":
    main()