P="ABCDEFGHIJKLMNOPQRSTUVWXYZ_."
while(True):
    parts=input().strip().split()
    k=int(parts[0])
    if k==0:
        break
    s = parts[1]
    res=''
    for i in range(len(s)):
        index=P.index(s[i])
        res+=P[(index+k)%28]
    print(res[::-1])