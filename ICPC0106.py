def coso(num,b):
    res=''
    while num > 0:
        tmp=num%b
        if tmp>=10:
            if tmp==10:
                tmp='A'
            elif tmp==11:
                tmp='B'
            elif tmp==12:
                tmp='C'
            elif tmp==13:
                tmp='D'
            elif tmp==14:
                tmp='E'
            else:
                tmp='F'
        res+=str(tmp)
        num//=b
    return res[::-1]
def main():
    for _ in range(int(input())):
        b=int(input())
        s=input()
        num=int(s,2)
        print(coso(num,b))
if __name__=='__main__':
    main()