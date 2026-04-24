for _ in range(int(input())):
    a=input()
    res=""
    for i in range(0,len(a),+2):
        alpha=a[i]
        for j in range(int(a[i+1])):
            res+=alpha
    print(res)