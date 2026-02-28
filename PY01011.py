def tn(a):
    s=str(a)
    return int(s+s[::-1])
def main():
    for _ in range(int(input())):
        a=int(input())
        for i in range(0,a,2):
            if '1' in str(i) or '3' in str(i) or '5' in str(i) or '7' in str(i) or '9' in str(i):
                continue
            if tn(i) <a and len(str(tn(i)))%2==0: print(tn(i),end=' ')
        print()
if __name__=="__main__":
    main()