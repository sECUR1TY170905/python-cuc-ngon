def gcd(a,b):
    if b==0: return a
    return gcd(b,a%b)
def main():
    for _ in range(int(input())):
        a=input()
        b=int(a[::-1])
        if gcd(int(a),b)==1:
            print("YES")
        else: print("NO")
if __name__=="__main__":
    main()