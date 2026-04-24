for _ in range(int(input())):
    stack=[]
    s=input()
    cnt=1
    res=''
    for i in s:
        if i=='(':
            stack.append(cnt)
            res+=str(cnt) + " "
            cnt+=1
        elif i==')':
            res+=str(stack.pop())+ " "
    print(res)
