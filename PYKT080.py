n,m=map(int,input().split())
matrix=[]
visited=[[False for _ in range(n)]for _ in range(m)]
for i in range(n):
    row=list(map(int,input().split()))
    matrix.append(row)
count=0
dx=[-1,-1,-1,0,1,1,1,0]
dy=[-1,0,1,1,1,0,-1,-1]
for i in range(n):
    for j in range(m):
        if matrix[i][j]==-1:
            for k in range (8):
                index1=i+dx[k]
                index2=j+dy[k]
                if 0<=index1<n and 0<=index2<m and not visited[index1][index2]:
                    count+=matrix[index1][index2]
                    visited[index1][index2]=True
print(count)