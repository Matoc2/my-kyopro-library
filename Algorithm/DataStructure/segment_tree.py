# Segment Tree（セグメント木）
# 参考URL：https://atcoder.github.io/ac-library/production/document_ja/segtree.html
# URL：https://github.com/Matoc2/my-kyopro-library/blob/main/Algorithm/DataStructure/segment_tree.py
# 0-indexで作成している
# 半開区間[l, r)なので右端を含まないことに注意
# 一点更新・区間取得を高速に行うデータ構造
# 初期化：O(N)、一点更新：O(log N)、区間取得：O(log N)
# セグ木上の二分探索：O(log N)
# 空間計算量：O(N)
# 計算量は演算opと判定関数fがO(1)であることを仮定する

# 演算opが満たすべき条件（モノイド）
# 1. 結合法則：op(op(a, b), c) == op(a, op(b, c))
# 2. 単位元：op(a, e) == op(e, a) == a
# 交換法則は不要（文字列結合なども可能）
# 引き算や割り算は結合法則を満たさないので使用不可

from operator import add, mul, xor, and_, or_
from math import gcd, lcm


class SegTree:
    def __init__(self, A, op, e):
        # A：初期配列
        # op：演算方法（min, max, add, mul, gcdなど）
        # e：単位元（演算しても元の値が変化しない値）
        # 例：min(5, inf) = 5、5 + 0 = 5、5 * 1 = 5
        # 初期化はO(N)

        self.n = len(A)
        self.op = op
        self.e = e

        # N以上の最小の2のべき乗を求める
        # 例：N = 5ならsize = 8、N = 8ならsize = 8
        # 完全二分木の形にすることで配列で管理しやすくする
        self.size = 1
        while self.size < self.n:
            self.size *= 2

        # 根を1-indexとして木を管理する（tree[0]は使用しない）
        # 親：i // 2
        # 左の子：2 * i
        # 右の子：2 * i + 1
        # 葉：self.size ～ 2 * self.size - 1
        self.tree = [e] * (2 * self.size)

        # 葉に初期配列を格納する
        # 例：A = [3, 1, 4, 1, 5]、op = minの場合
        # 葉は[3, 1, 4, 1, 5, inf, inf, inf]となる
        # 余った部分には単位元が入っているので演算結果に影響しない
        for i in range(self.n):
            self.tree[self.size + i] = A[i]

        # 下から順に左右の子を演算して親の値を決定する
        # 例：op = minなら左右の子の小さい方を親に格納する
        for i in range(self.size - 1, 0, -1):
            self.tree[i] = self.op(
                self.tree[2 * i],
                self.tree[2 * i + 1]
            )

    def update(self, i, x):
        # A[i]の値をxに変更する。O(log N)
        # 加算ではなく上書きなので注意
        # 加算したい場合はseg.update(i, seg.get(i) + x)

        # 配列の添字をセグ木の葉の位置に変換する
        i += self.size
        self.tree[i] = x

        # 変更の影響を受ける親のみを更新する
        # 葉から根までの高さはO(log N)
        while i > 1:
            i //= 2
            self.tree[i] = self.op(
                self.tree[2 * i],
                self.tree[2 * i + 1]
            )

    def get(self, i):
        # A[i]の現在の値を取得する。O(1)
        # 元の配列Aはupdateしても更新されないため注意
        return self.tree[self.size + i]

    def prod(self, l, r):
        # 区間[l, r)の演算結果を取得する。O(log N)
        # PythonのスライスA[l:r]と同じ範囲
        # 例：prod(1, 4)ならA[1], A[2], A[3]が対象
        # l == rの場合は空区間なので単位元を返す

        # 配列の添字をセグ木の葉の位置に変換する
        l += self.size
        r += self.size

        # 左側と右側の演算結果をそれぞれ管理する
        # 文字列結合など演算順序が重要な場合にも対応するため
        left = self.e
        right = self.e

        while l < r:

            # lが奇数なら右の子
            # 親に移動すると範囲外の左の子まで含まれるため
            # 現在のノードを採用してlを1つ右に移動する
            if l % 2 == 1:
                left = self.op(left, self.tree[l])
                l += 1

            # rが奇数ならrの左隣のノードを採用する
            # 半開区間なのでr自身は含めない
            # 右側は後から取得するノードほど左に位置するので
            # 演算の順番に注意する
            if r % 2 == 1:
                r -= 1
                right = self.op(self.tree[r], right)

            # 左右の端を処理したので親に移動する
            l //= 2
            r //= 2

        # 左側と右側の演算結果を結合する
        return self.op(left, right)

    def all_prod(self):
        # 全区間[0, N)の演算結果を取得する。O(1)
        # 根には常に全区間の演算結果が格納されている
        return self.tree[1]

    def max_right(self, l, f):
        # lを固定してf(prod(l, r))がTrueとなる最大のrを返す
        # 左から右へ探索する。O(log N)
        # 最後まで条件を満たす場合はNを返す
        # f(e) == Trueである必要がある
        # 区間を広げるとTrue → Falseとなる単調性が必要

        # 例：区間最大値を管理している場合
        # seg.max_right(l, lambda x: x < K)
        # l以降で初めてA[i] >= Kとなるiを返す

        # 探索開始位置が配列の末尾なら探索する要素がない
        if l == self.n:
            return self.n

        # 配列の添字をセグ木の葉の位置に変換する
        l += self.size

        # これまでに条件を満たした区間の演算結果
        sm = self.e

        while True:

            # lが偶数（左の子）なら親に移動する
            # 左端を変えずに、より大きな区間を確認できる
            while l % 2 == 0:
                l //= 2

            # 現在の区間を追加すると条件を満たさなくなる場合
            # このノードの内部に境界が存在する
            if not f(self.op(sm, self.tree[l])):

                # 葉に到達するまで木を下る
                while l < self.size:

                    # 左側から探索したいので左の子に移動する
                    l *= 2

                    # 左の子を追加しても条件を満たす場合
                    # 左の区間を採用して右の子を探索する
                    if f(self.op(sm, self.tree[l])):
                        sm = self.op(sm, self.tree[l])
                        l += 1

                    # 条件を満たさない場合は
                    # 左の子の内部に境界があるのでそのまま下る

                # 葉の位置を元の配列の添字に戻す
                return l - self.size

            # 条件を満たしたので現在の区間を採用する
            sm = self.op(sm, self.tree[l])

            # 右隣の区間に移動する
            l += 1

            # l & -lで最下位の立っているビットを取得する
            # lが2のべき乗なら(l & -l) == lとなる
            # 現在の階層の右端を越えたので探索終了
            if (l & -l) == l:
                break

        # 最後まで条件を満たした場合
        return self.n

    def min_left(self, r, f):
        # rを固定してf(prod(l, r))がTrueとなる最小のlを返す
        # 右から左へ探索する。O(log N)
        # 最後まで条件を満たす場合は0を返す
        # f(e) == Trueである必要がある
        # 区間を広げるとTrue → Falseとなる単調性が必要

        # 例：区間最大値を管理している場合
        # seg.min_left(r, lambda x: x < K) - 1
        # r未満で最後にA[i] >= Kとなるiを返す
        # 存在しない場合は-1

        # 探索開始位置が0なら探索する要素がない
        if r == 0:
            return 0

        # 配列の添字をセグ木の葉の位置に変換する
        r += self.size

        # これまでに条件を満たした区間の演算結果
        sm = self.e

        while True:

            # 半開区間なのでr自身を含めない
            r -= 1

            # rが奇数（右の子）なら親に移動する
            # 右端を変えずに、より大きな区間を確認できる
            while r > 1 and r % 2 == 1:
                r //= 2

            # 現在の区間を追加すると条件を満たさなくなる場合
            # このノードの内部に境界が存在する
            # 右から探索するため演算順序に注意する
            if not f(self.op(self.tree[r], sm)):

                # 葉に到達するまで木を下る
                while r < self.size:

                    # 右側から探索したいので右の子に移動する
                    r = 2 * r + 1

                    # 右の子を追加しても条件を満たす場合
                    # 右の区間を採用して左の子を探索する
                    if f(self.op(self.tree[r], sm)):
                        sm = self.op(self.tree[r], sm)
                        r -= 1

                    # 条件を満たさない場合は
                    # 右の子の内部に境界があるのでそのまま下る

                # 条件を満たさない要素の1つ右が左端となる
                return r + 1 - self.size

            # 条件を満たしたので現在の区間を採用する
            sm = self.op(self.tree[r], sm)

            # rが2のべき乗なら現在の階層の左端に到達している
            # これ以上左に探索する区間が存在しないので終了
            if (r & -r) == r:
                break

        # 最後まで条件を満たした場合
        return 0


# ==================================================
# 演算別テンプレート
# ==================================================

# seg = SegTree(A, min, float("inf"))     # 区間最小値
# seg = SegTree(A, max, -float("inf"))    # 区間最大値
# seg = SegTree(A, add, 0)                # 区間和
# seg = SegTree(A, mul, 1)                # 区間積
# seg = SegTree(A, gcd, 0)                # 区間最大公約数（非負整数）
# seg = SegTree(A, lcm, 1)                # 区間最小公倍数（非負整数）
# seg = SegTree(A, xor, 0)                # 区間XOR
# seg = SegTree(A, and_, -1)              # 区間AND
# seg = SegTree(A, or_, 0)                # 区間OR

# 初期配列が存在しない場合
# seg = SegTree([0] * N, add, 0)
# seg = SegTree([float("inf")] * N, min, float("inf"))
# seg = SegTree([-float("inf")] * N, max, -float("inf"))

# MODを取りながら区間積を求める場合
# MOD = 998244353
# seg = SegTree([x % MOD for x in A], lambda x, y: x * y % MOD, 1)
# seg.update(i, x % MOD)


# ==================================================
# 使い方の例
# ==================================================

# A = [3, 1, 4, 1, 5, 9]
# N = len(A)
# seg = SegTree(A, min, float("inf"))

# print(seg.get(2))       # A[2]の値を取得 → 4
# print(seg.prod(0, 3))   # min([3, 1, 4]) → 1
# print(seg.prod(2, 5))   # min([4, 1, 5]) → 1
# print(seg.prod(4, 6))   # min([5, 9]) → 5
# print(seg.all_prod())   # 配列全体の最小値 → 1

# seg.update(2, 0)        # A[2]を0に変更
#                         # [3, 1, 0, 1, 5, 9]

# print(seg.get(2))       # 更新後のA[2] → 0
# print(seg.prod(0, 3))   # min([3, 1, 0]) → 0
# print(seg.all_prod())   # 配列全体の最小値 → 0


# ==================================================
# よく使う操作
# ==================================================

# seg.update(i, x)                       # i番目をxに変更
# seg.update(i, seg.get(i) + x)          # i番目にxを加算
# seg.update(i, seg.get(i) - x)          # i番目からxを減算
# seg.update(i, max(seg.get(i), x))      # chmax
# seg.update(i, min(seg.get(i), x))      # chmin

# seg.prod(l, r)                         # [l, r)
# seg.prod(l, r + 1)                     # [l, r]
# seg.prod(0, i)                         # iより左の区間
# seg.prod(i + 1, N)                     # iより右の区間
# seg.prod(0, i + 1)                     # i以下の区間
# seg.prod(i, N)                         # i以上の区間

# 問題文が1-indexかつ閉区間[L, R]の場合
# seg.prod(L - 1, R)

# セグ木の現在の配列を復元する。O(N)
# A = [seg.get(i) for i in range(N)]


# ==================================================
# セグ木上の二分探索 O(log N)
# ==================================================

# 通常の二分探索 + prod()の場合はO(log^2 N)
# セグ木の内部構造を利用することでO(log N)に改善できる

# max_right(l, f)：左端lを固定して右方向に探索
# min_left(r, f)：右端rを固定して左方向に探索

# 使用条件
# 1. f(単位元) == True
# 2. 区間を広げるにつれてTrue → Falseとなる単調性が必要
# 3. 同じ引数に対して判定結果が変化しないこと


# ==================================================
# 区間最大値を利用した探索
# ==================================================

# A = [2, 1, 4, 3, 5, 8, 6, 7]
# N = len(A)
# seg = SegTree(A, max, -float("inf"))

# K = 6
# L = 1
# R = 7

# L以降で初めてA[i] >= Kとなるiを取得
# 存在しない場合はN
# ans = seg.max_right(L, lambda x: x < K)
# print(ans)  # 5（A[5] = 8）

# R未満で最後にA[i] >= Kとなるiを取得
# 存在しない場合は-1
# ans = seg.min_left(R, lambda x: x < K) - 1
# print(ans)  # 6（A[6] = 6）


# ==================================================
# 区間最小値を利用した探索
# ==================================================

# A = [8, 7, 5, 3, 2, 6, 1]
# N = len(A)
# seg = SegTree(A, min, float("inf"))

# K = 3

# 先頭から初めてA[i] <= Kとなるiを取得
# 存在しない場合はN
# ans = seg.max_right(0, lambda x: x > K)
# print(ans)  # 3（A[3] = 3）

# 末尾から初めてA[i] <= Kとなるiを取得
# 存在しない場合は-1
# ans = seg.min_left(N, lambda x: x > K) - 1
# print(ans)  # 6（A[6] = 1）


# ==================================================
# 区間和を利用した探索
# ==================================================

# 要素がすべて非負の場合に使用可能
# 負の値があると単調性が崩れる可能性がある

# A = [2, 3, 1, 4, 5]
# N = len(A)
# seg = SegTree(A, add, 0)

# K = 7

# 先頭からの累積和が初めてK以上となる添字
# ans = seg.max_right(0, lambda x: x < K)
# print(ans)  # 3（2 + 3 + 1 + 4 = 10）

# 先頭からの累積和がK以下となる最大の要素数
# ans = seg.max_right(0, lambda x: x <= K)
# print(ans)  # 3（2 + 3 + 1 = 6）

# Lからの区間和がK以下となる最大の要素数
# L = 1
# ans = seg.max_right(L, lambda x: x <= K) - L
# print(ans)  # 2（3 + 1 = 4）

# 末尾からの累積和が初めてK以上となる添字
# ans = seg.min_left(N, lambda x: x < K) - 1
# print(ans)  # 3（5 + 4 = 9）


# ==================================================
# 探索条件早見表
# ==================================================

# 区間最大値
# A[i] >= K → lambda x: x < K
# A[i] >  K → lambda x: x <= K

# 区間最小値
# A[i] <= K → lambda x: x > K
# A[i] <  K → lambda x: x >= K

# 区間和（非負の配列）
# 累積和 >= K → lambda x: x < K   （K > 0）
# 累積和 >  K → lambda x: x <= K  （K >= 0）

# 条件を初めて満たす要素の添字を求める場合
# 右方向：seg.max_right(L, f)
# 左方向：seg.min_left(R, f) - 1

# 条件を満たす要素が存在しない場合
# 右方向：N
# 左方向：-1（min_leftの戻り値から1を引いた場合）