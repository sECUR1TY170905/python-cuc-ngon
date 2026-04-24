import re
def cmp(a):
    return (-a[1],a[0])
def check(a):
    res=""
    for i in range(len(a)):
        if a[i].isdigit() is False:
            res+=a[i]
    return res
def main():
    n=int(input())
    dict={}
    for i in range(n):
        s=input().lower()
        s=re.sub(r"[^a-z0-9]"," ",s)
        l1=list(s.split())
        for i in l1:
            i=check(i)
            if i!="":
                dict[i]=dict.get(i,0)+1
    data=list(dict.items())
    data.sort(key=cmp)
    for i in data:
        print(f"{i[0]} {i[1]}")
if __name__=="__main__":
    main()
