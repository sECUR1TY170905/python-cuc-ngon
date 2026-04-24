s=input()
sum=0
if s[0]=='-':
    s=s[1:]
while len(s)>1:
    sum+=1
    tong=0
    for i in s:
        tong+=ord(i)-ord('0')
    s=str(tong)
print(sum)
