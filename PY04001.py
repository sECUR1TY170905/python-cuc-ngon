import math


class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def distance(self,other):
        return '{:.4f}'.format(math.sqrt(pow(self.x-other.x,2)+pow(self.y-other.y,2)))\
        #x = 3.14159265
        #(f"Kết quả là: {x:.4f}")
        # Output: Kết quả là: 3.1416 (Nó tự làm tròn số cuối lên)
def Decimal(a):
    return float(a)
if __name__ == '__main__':
    t = int(input())
    while t > 0:
        arr = input().split()
        p1 = Point(Decimal(arr[0]), Decimal(arr[1]))
        p2 = Point(Decimal(arr[2]), Decimal(arr[3]))
        print(p1.distance(p2))
        t -= 1