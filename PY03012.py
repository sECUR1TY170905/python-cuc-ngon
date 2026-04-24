def cmp(s):
    return (-s['correct'],s['submit'],s['name'])
def main():
    n=int(input())
    A=[]
    for i in range(n):
        ten=input()
        t,s=map(int,input().split())
        sinhvien={"name":ten,
                  "correct":t,
                  "submit":s}
        A.append(sinhvien)
    A.sort(key=cmp)
    for x in A:
        print(f"{x['name']} {x['correct']} {x['submit']}")
if __name__=="__main__":
    main()
