#from bisect import bisect_left, bisect_right

# 参考URL：https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_x?utm_source=chatgpt.com
# 提出URL：https://atcoder.jp/contests/tessoku-book/submissions/81764878
#　Github URL:https://github.com/Matoc2/my-kyopro-library/blob/main/Algorithm/DP/lis.py
# LIS (Longest Increasing Subsequence)
# 最長増加部分列
#
# strict=True  : 狭義単調増加 (a < b)
# strict=False : 広義単調増加 (a <= b)

def lis(Array, strict=True):
    # 最長増加部分列の長さを返す。
    # 時間計算量：O(N log N)
    # 空間計算量：O(N)

    dp = []

    if strict:
        search = bisect_left
    else:
        search = bisect_right

    for a in Array:
        # dp[i] は長さ i+1 の増加部分列の末尾の最小値
        pos = search(dp, a)

        if pos == len(dp):
            dp.append(a)
        else:
            dp[pos] = a

    return len(dp)


def restore_lis(Array, strict=True):
    # 最長増加部分列を1つ復元して返す。
    # 時間計算量：O(N log N)
    # 空間計算量：O(N)

    N = len(Array)

    if N == 0:
        return []

    dp = []
    index = []
    prev = [-1] * N

    if strict:
        search = bisect_left
    else:
        search = bisect_right

    for i, a in enumerate(Array):
        pos = search(dp, a)

        # 直前の要素の添字を記録する
        if pos > 0:
            prev[i] = index[pos - 1]

        if pos == len(dp):
            dp.append(a)
            index.append(i)
        else:
            dp[pos] = a
            index[pos] = i

    # 末尾から直前の要素をたどって復元する
    result = []
    now = index[-1]

    while now != -1:
        result.append(Array[now])
        now = prev[now]

    result.reverse()

    return result


# 使い方の例
# A = [3, 1, 2, 2, 5, 4]
#
# print(lis(A))                      # 3
# print(lis(A, strict=False))        # 4
#
# print(restore_lis(A))              # [1, 2, 4]
# print(restore_lis(A, strict=False)) # [1, 2, 2, 4]

#鉄則A24解答
# N = int(input())
# A = list(map(int,input().split()))
#
# print(lis(A))
