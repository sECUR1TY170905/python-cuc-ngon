n=int(input())
while(n!=0):
    l1=list()
    for i in range(n):
        s=input()
        while(s[0]=='0'):
            s=s[1:]
        l1.append(int(s))
    l1.sort()
    if l1[0]!=l1[len(l1)-1]:
        print(f"{l1[0]} {l1[len(l1)-1]}")
    else:
        print("BANG NHAU")
    n=int(input())