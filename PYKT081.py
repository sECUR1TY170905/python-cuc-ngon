for _ in range(int(input())):
    ip=input()
    l1=list(ip.split("."))
    check=True
    if len(l1) !=4:
        check=False
    if check:
        for i in l1:
            if i.isdigit() == False:
                check=False
                break
            if len(i)>1 and i[0]=='0':
                check=False
        if check:
            for i in l1:
                i=int(i)
                if i<0 or i>255:
                    check=False
                    break
    if check:
        print("YES")
    else: print("NO")