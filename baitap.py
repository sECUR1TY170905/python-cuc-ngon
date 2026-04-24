#import re
#n=input()
#if re.search(r"[a-z]",n) and re.search(r"[A-Z]",n) and re.search(r"[$#@]",n) and len(n)>=6 and len(n)<=16:
    #print("YES")
#else:
    #print("NO")
#s1="pqrsfgh"
#s2="pqrsfgh"
#se=set()
#res=list()
#for i in range(0, len(s1)):
    #n=len(se)
    #se.add(s1[:i])
    #se.add(s2[:i])
    #if(len(se)==n+1):  res.append(s1[:i])
#print(res[-1])
# stack[-1]
# s='((()'
# max_len=0
# for i in range(0,len(s)):
#     if s[i]=='(':
#         stack.append(i)
#     else:
#         stack.pop()
#         if not stack:
#             stack.append(i)
#         else:
#             cur=i-stack[-1]
# class BankAccount:
#     def __init__(self,account_number,date_of_opening,balance=0.0,customer_name):
#         self.__account_number=account_number
#         self.__customer_name=customer_name
#         self.__date_of_opening=date_of_opening
#         self.__balance=balance
#     def deposit(self,value):
#         if value>0:
#             self.balance+=value
#         else:
#             print("So tien gui phai lon hon 0")
#     def withdraw(self,value):
#         if 0<value<self.balance:
#             self.balance-=value
#         else:
#             print("So du 0 hop le")
#     def check_balance(self):

# def chuan_hoa_ngay_sinh(s):
#     # Tách ngày, tháng, năm dựa trên dấu /
#     parts = s.split('/')
#
#     # Chuẩn hóa từng phần: ngày (2 chữ số), tháng (2 chữ số), năm (4 chữ số)
#     d = parts[0].zfill(2)
#     m = parts[1].zfill(2)
#     y = parts[2].zfill(4)
#
#     return f"{d}/{m}/{y}"
#
#
# # Ví dụ
# print(chuan_hoa_ngay_sinh("5/2/2002"))  # Output: 05/02/2002
# print(chuan_hoa_ngay_sinh("15/12/1999"))  # Output: 15/12/1999
# from datetime import datetime
#
# t1 = datetime.strptime("08:30:00", "%H:%M:%S")
# t2 = datetime.strptime("10:45:30", "%H:%M:%S")
#
# delta = t2 - t1
# 
# # Lấy tổng số giây chênh lệch
# tong_so_giay = delta.total_seconds()
#
# # Chuyển đổi ngược lại ra giờ, phút
# gio = int(tong_so_giay // 3600)
# phut = int((tong_so_giay % 3600) // 60)
#
# print(f"Thời gian trôi qua: {gio} giờ {phut} phút")
# from datetime import datetime
#
# # 1. Chuẩn bị chuỗi thời gian (có thể từ input)
# s1 = "01/01/2024"
# s2 = "17/03/2026"
#
# # 2. Chuyển chuỗi thành đối tượng datetime
# format_str = "%d/%m/%Y"
# d1 = datetime.strptime(s1, format_str)
# d2 = datetime.strptime(s2, format_str)
#
# # 3. Thực hiện phép trừ
# diff = d2 - d1
#
# # 4. Lấy kết quả
# print(f"Số ngày chênh lệch: {diff.days} ngày")