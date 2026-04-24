import math
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self, other):
        x=math.sqrt(pow(self.x-other.x,2)+pow(self.y-other.y,2))
        return float(x)
class Triangle:
    def __init__(self,a,b,c):
        self.a=a
        self.b=b
        self.c=c
    def chuvi(self):
        cv=self.a+self.b+self.c
        return (f"{cv:.3f}")
def main():
    for _ in range(int(input())):
        x1,x2,d1,d2,g1,g2=map(float,input().split())
        x=Point(x1,x2)
        d=Point(d1,d2)
        g=Point(g1,g2)
        a=x.distance(d)
        b=x.distance(g)
        c=d.distance(g)
        if a+b>c and a+c>b and b+c>a:
            res=Triangle(a,b,c)
            print(res.chuvi())
        else:
            print("INVALID")
if __name__=="__main__":
    main()