s=input()
countlow=0
countupper=0
for i in range(len(s)):
    if s[i].islower():
        countlow+=1
    elif s[i].isupper():
        countupper+=1
if countlow>=countupper:
    print(s.lower())
else:
    print(s.upper())