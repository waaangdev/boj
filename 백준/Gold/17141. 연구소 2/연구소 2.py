import sys
from collections import deque
import random
import math
import heapq #minheap

input = lambda: sys.stdin.readline().rstrip()
print = lambda *a,end='\n': sys.stdout.write(' '.join(map(str,a))+end)

#n = int(input())
#li = list(map(int,input().split()))

sys.setrecursionlimit(100010)
sys.set_int_max_str_digits(101000)

n,m  = list(map(int,input().split()))

maps =[list(map(int,input().split())) for i in range(n)]
rr=-1
asd = 0
for i in range(n):
    asd+=n-maps[i].count(1)

for i in range(2**10+1):
    q = deque([])
    c=  0
    i2 = i
    bang =[[1 for i in range(n)] for i in range(n)]
    for j in range(n):
        for k in range(n):
            if (maps[j][k]==2):
                if(i2%2==1):
                    c+=1
                    q.append([j,k])
                    bang[j][k] = 0
                i2//=2
    if(c!=m):
        continue
    t = 0
    while q:
        t+=1
        a= len(q)
        for _ in range(a):
            qpop = q.popleft()
            for k in range(4):
                ni = qpop[0]+[[0,1],[1,0],[0,-1],[-1,0]][k][0]
                nj = qpop[1]+[[0,1],[1,0],[0,-1],[-1,0]][k][1]
                if(-1 < ni < n and -1 < nj < n):
                    if(bang[ni][nj] and maps[ni][nj]!=1):
                        bang[ni][nj] = 0
                        q.append([ni,nj])
    asdf = 0
    for j in range(n):
        asdf+=bang[j].count(0)

    if(asd==asdf):
        if(rr==-1 or rr > t-1):
            rr =t-1
print(rr)