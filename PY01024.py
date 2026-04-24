def checkDigits(n):
    sum=0
    for i in range(len(n)-1):
        if abs(int(n[i])-int(n[i+1]))!=2: return False
        sum+=int(n[i])
    sum+=int(n[len(n)-1])
    if sum%10==0: return True
    return False
def main():
    for _ in range(int(input())):
        n=input()
        if checkDigits(n): print("YES")
        else: print("NO")
if __name__=="__main__":
    main()