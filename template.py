from more_itertools import distinct_permutations #重複なし順列全列挙
from itertools import accumulate,groupby,cycle,repeat,chain,product,combinations,permutations
from bisect import bisect_left, bisect_right
from collections import defaultdict,Counter,deque #most_commonで最頻値を出せる
from heapq import heappush,heappop,nlargest
from math import sqrt,isqrt,factorial,gcd,lcm #factrialは階乗,gcdはユークリッド
from sys import setrecursionlimit, stdin; setrecursionlimit(1<<30)
from functools import cache #メモ化再起
import sys
from sortedcontainers import SortedSet, SortedDict, SortedList

#事前コードURL:https://github.com/Matoc2/my-kyopro-library

#使えばコーディング量減らせるかも
#2進数変換
# N = list(bin(n)[2:])
#alfhabet ="abcdefghijklmnopqrstuvwxyz"
#Alfhabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
# def right_rot90(S):
#   return list(zip(*S[::-1]))
#幅優先の時に使う
##斜めあり
# dx = [1, 0, -1, 0, 1, 1, -1, -1]
# dy = [0, 1, 0, -1, 1, -1, 1, -1]
##斜めなし
#dx = [1, 0, -1, 0]
#dy = [0, 1, 0, -1]
# ASCLL = [False] * 256 #ord()で管理
# INF = float('inf')
# mod = 10**9+7
# mod = 998244353
#input = sys.stdin.readline #なんか危なそうな時だけ使う

#参照URL達
"""

"""

#考察コメント（意味ない文字列にしてるだけ）
"""

"""

#ここからコード書く
N = int(input())
X,Y = map(int,input().split())
A = list(map(int,input().split()))