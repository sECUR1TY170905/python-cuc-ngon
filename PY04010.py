class ThiSinh:
    def __init__(self,ten,ns,d1,d2,d3):
        self.ten=ten
        parts=ns.split('/')
        ns=parts[0].zfill(2)+'/'+parts[1].zfill(2)+'/'+parts[2]
        self.ns=ns
        self.d1=d1
        self.d2=d2
        self.d3=d3
    def tongdiem(self):
        x=self.d1+self.d2+self.d3
        return (f"{x:.1f}")
    def out(self):
        print(f"{self.ten} {self.ns} {self.tongdiem()}")
def main():
    ten=input()
    ns=input()
    d1=float(input())
    d2=float(input())
    d3=float(input())
    a=ThiSinh(ten, ns, d1, d2, d3)
    a.out()
if __name__ == '__main__':
    main()

