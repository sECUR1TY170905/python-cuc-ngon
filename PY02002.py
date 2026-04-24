fibo=[]
def fibonaci():
    fibo.append(1)
    fibo.append(1)
    for i in range(2,93):
        fibo.append(fibo[i-2]+fibo[i-1])
def main():
    fibonaci()
    for _ in range(int(input())):
        a,b=map(int,input().split())
        for i in range(a-1,b):
            print(fibo[i],end=" ")
        print()
if __name__=="__main__":
    main()