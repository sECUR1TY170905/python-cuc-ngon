n=int(input())
A=[]
total=0
for i in range(n):
    s=input()
    row=list(s)
    cnt=0
    for j in range(len(row)):
        if row[j]=='C': cnt+=1
    total+=(cnt*(cnt-1))//2
    A.append(row)
for i in range(n):
    cnt=0
    for j in range(n):
        if A[j][i]=='C': cnt+=1

    total += (cnt * (cnt - 1)) // 2
print(total)