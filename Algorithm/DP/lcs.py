# LCS (Longest Common Subsequence)
# 最長共通部分列
#部分列ということに注意！
# 文字列・整数配列の両方に対応

# 参考URL：https://atcoder.jp/contests/tessoku-book/tasks/tessoku_book_t
# 提出URL：https://atcoder.jp/contests/tessoku-book/submissions/81772609
#　Github URL:https://github.com/Matoc2/my-kyopro-library/blob/main/Algorithm/DP/lcs.py

def lcs(S, T):
    # 最長共通部分列の長さを返す。
    # 時間計算量：O(NM)
    # 空間計算量：O(NM)

    N = len(S)
    M = len(T)

    dp = [[0] * (M + 1) for _ in range(N + 1)]

    # dp[i][j] は S の先頭 i 個と T の先頭 j 個の
    # 最長共通部分列の長さ

    for i in range(N):
        for j in range(M):
            if S[i] == T[j]:
                dp[i + 1][j + 1] = dp[i][j] + 1
            else:
                dp[i + 1][j + 1] = max(
                    dp[i][j + 1],
                    dp[i + 1][j]
                )

    return dp[N][M]


def restore_lcs(S, T):
    # 最長共通部分列を1つ復元して返す。
    # 時間計算量：O(NM)
    # 空間計算量：O(NM)

    N = len(S)
    M = len(T)

    dp = [[0] * (M + 1) for _ in range(N + 1)]

    for i in range(N):
        for j in range(M):
            if S[i] == T[j]:
                dp[i + 1][j + 1] = dp[i][j] + 1
            else:
                dp[i + 1][j + 1] = max(
                    dp[i][j + 1],
                    dp[i + 1][j]
                )

    # DPテーブルの右下から復元する
    result = []
    i = N
    j = M

    while i > 0 and j > 0:
        if S[i - 1] == T[j - 1]:
            result.append(S[i - 1])
            i -= 1
            j -= 1

        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1

        else:
            j -= 1

    # 末尾から復元しているため反転する
    result.reverse()

    # 入力が文字列の場合は文字列として返す
    if isinstance(S, str):
        return "".join(result)

    return result


# 使い方の例
# S = "ABCDEF"
# T = "ACEF"
#
# print(lcs(S, T))          # 4
# print(restore_lcs(S, T))  # ACEF
#
# A = [1, 2, 3, 4, 5]
# B = [1, 3, 5]
#
# print(lcs(A, B))          # 3
# print(restore_lcs(A, B))  # [1, 3, 5]

#鉄則A20解答
# S = input()
# T = input()
# print(lcs(S,T))