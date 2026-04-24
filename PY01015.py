for _ in range(int(input())):
    a = input()
    check = False
    for i in range(len(a) - 1):
        if (a[i] > a[i + 1]): check = True
    if check == True:
        print("NO")
    else:
        print("YES")