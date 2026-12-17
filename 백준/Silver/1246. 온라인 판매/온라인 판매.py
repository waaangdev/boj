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

n,m = list(map(int,input().split()))
li = []
for i in range(m):
    li.append(int(input()))

li.sort()
li.reverse()
rr= (0, 0, 0)
for i in range(min(n,m)):
    d = (i+1)*li[i]
    rr = max(rr,(d,i,li[i]))
print(rr[2],rr[0])