for j in range(int(input())):
    a=input()
    check=True
    for i in range(len(a)):
        if a[i]!='4' and a[i]!='7': check=False
    if check==True:
        print("YES")
    else:
        print("NO")