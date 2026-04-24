n=input()
res=""
while len(n)%3!=0:
    n='0'+n
for i in range(len(n),2,-3):
    b=n[i-3:i:]
    res+=str(int(b,2))
print(res[::-1])