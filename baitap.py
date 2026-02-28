thang_1=['A','B','C','D','E']
thang_2=['B','C','F','G','A']
thang_3=['A','B','H','I','C']
se1=set(thang_1)
se2=set(thang_2)
se3=set(thang_3)
print(se1&se2&se3)
print(se3-set(se1|se2))
