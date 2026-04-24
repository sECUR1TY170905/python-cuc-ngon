from datetime import datetime
from functools import cmp_to_key
class Gamer:
    def __init__(self,id,name,den,di):
        self.id=id
        self.name=name
        format_str="%H:%M"
        t1=datetime.strptime(den,format_str)
        t2=datetime.strptime(di, format_str)
        delta=t2-t1
        self.total=delta.total_seconds()
    def giophut(self):
        gio=int(self.total//3600)
        phut=int(self.total%3600)//60
        return f"{gio} gio {phut} phut"
    def out(self):
        print(f"{self.id} {self.name} {self.giophut()}")
def main():
    res=list()
    for _ in range(int(input())):
        id=input()
        name=input()
        den=input()
        di=input()
        a=Gamer(id,name,den,di)
        res.append(a)
    res.sort(key=lambda e: (-e.total))
    for i in res:
        i.out()
if __name__ == '__main__':
    main()
