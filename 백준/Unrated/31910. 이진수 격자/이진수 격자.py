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

n = int(input())
maps = [list(map(int,input().split())) for i in range(n)]


for i in range(n):
    for j in range(n):
        if(i==0 and j == 0):
            pass
        elif(i==0):
            maps[i][j] += maps[i][j-1]*2    
        elif(j==0):
            maps[i][j] += maps[i-1][j]*2    
        else:
            maps[i][j] += max(maps[i-1][j]*2,maps[i][j-1]*2)
print(maps[-1][-1])