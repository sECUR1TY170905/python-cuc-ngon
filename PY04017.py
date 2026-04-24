from datetime import datetime
class Cuaro:
    def __init__(self,ten,dvi,dich):
        self.ten=ten
        format_str="%H:%M"
        t1=datetime.strptime("6:00",format_str)
        self.dvi=dvi
        part1=ten.split()
        part2=dvi.split()
        self.ma=""
        for i in part2:
            self.ma+=i[:1]
        for i in part1:
            self.ma+=i[:1]
        t2=datetime.strptime(dich,format_str)
        diff=t2-t1
        total=diff.total_seconds()
        time=total/3600
        self.time=120/time
        self.vt=round(120/time)
    def out(self):
        print(f"{self.ma} {self.ten} {self.dvi} {self.vt} "+"Km/h")
def main():
    res=[]
    for _ in range(int(input())):
        ten=input()
        dvi=input()
        dich=input()
        a=Cuaro(ten,dvi,dich)
        res.append(a)
    res.sort(key=lambda e: (-e.time))
    for i in res:
        i.out()
if __name__=="__main__":
    main()

