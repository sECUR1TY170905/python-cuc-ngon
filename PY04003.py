import math
class PhanSo:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def toigian(self):
        tmp=math.gcd(self.x,self.y)
        self.x//=tmp
        self.y//=tmp
        return (f"{self.x}/{self.y}")
def main():
    x,y=map(int,input().split())
    a=PhanSo(x,y)
    print(a.toigian())
if __name__=="__main__":
    main()