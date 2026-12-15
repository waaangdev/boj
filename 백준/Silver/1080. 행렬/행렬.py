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

n,m = list(map(int,input().split()))
li1 = [list(input()) for i in range(n)]
li2 = [list(input()) for i in range(n)]


rr =0
rr2= 0
for i in range(n):
    for j in range(m):
        if(li1[i][j]!=li2[i][j]):
            if(i+2 < n and j+2 < m):
                rr+=1
                for i2 in range(3):
                    for j2 in range(3):
                        li1[i+i2][j+j2] = str(1-int(li1[i+i2][j+j2]))
            else:
                rr2 = 1
# for i in li1:
#     print(*i)
if(rr2):
    print(-1)
else:
    print(rr)