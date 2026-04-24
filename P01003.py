for t in range(int(input())):
    arr=list(int(i) for i in input())
    for i in range(len(arr)-1,0,-1):
        if arr[i]>=5:
            arr[i-1]=arr[i-1]+1
        arr[i]=0
    if arr[0]==10:
        arr[0]=0
        arr=[1]+arr
    for i in range(0,len(arr),+1):
        print(arr[i],end="")
    print()