from collections import defaultdict

# Union-Find（素集合データ構造）
# Union-Findについての参考URL: https://note.nkmk.me/python-union-find/
#URL:https://github.com/Matoc2/my-kyopro-library/blob/main/Algorithm/Graph/union_find.py
#\(\alpha(n)\)についてはnが大きくてもめっちゃ小さいぐらいの認識(O(1))。逆アッカーマンなんて知らない
#0-indexで作成している
class UnionFind:
    def __init__(self, n):
        # 要素番号は 0 ～ n - 1。初期化は O(n)。
        self.n = n
        self.parents = [-1] * n

        # parents[i] < 0  → i はグループの代表で、-parents[i] が人数
        # parents[i] >= 0 → parents[i] は i の親の番号
        # 初期値の -1 は「自分が代表で、グループの人数は1人」を表す。

    def find(self, x):
        # x のグループの代表を返す。償却 O(α(n))。
        if self.parents[x] < 0:
            return x

        # 親をたどって代表を探し、x の親をその代表に付け替える。
        # 例: 3 → 2 → 0 なら、find(3) の後は 3 → 0 になる。
        # 次から親をたどる回数を減らせる。これが経路圧縮。
        self.parents[x] = self.find(self.parents[x])
        return self.parents[x]

    def union(self, x, y):
        # x と y が属するグループを結合する。償却 O(α(n))。
        x = self.find(x)
        y = self.find(y)

        # 代表が同じなら、すでに同じグループにいる。
        if x == y:
            return

        # 人数を負の数で持つので、値が小さい方が大きいグループ。
        # 例: -2 > -5 なら、x 側は2人、y 側は5人なので交換する。
        if self.parents[x] > self.parents[y]:
            x, y = y, x

        # x を代表とするグループに y 側の人数を足し、y の親を x にする。
        # 小さいグループを大きい方につなぎ、木が深くなりにくくする。
        self.parents[x] += self.parents[y]
        self.parents[y] = x

    def size(self, x):
        # x が属するグループの人数を返す。償却 O(α(n))。
        return -self.parents[self.find(x)]

    def same(self, x, y):
        # x と y が同じグループに属するか判定する。償却 O(α(n))。
        return self.find(x) == self.find(y)

    def members(self, x):
        # x が属するグループの要素を列挙する。O(n)。
        root = self.find(x)
        return [i for i in range(self.n) if self.find(i) == root]

    def roots(self):
        # 各グループの代表を列挙する。O(n)。
        return [i for i, parent in enumerate(self.parents) if parent < 0]

    def group_count(self):
        # 代表は1グループにつき1つなので、代表の数を返す。O(n)。
        return len(self.roots())

    def all_group_members(self):
        # 全要素を代表ごとに振り分ける。O(n)。
        group_members = defaultdict(list)
        for member in range(self.n):
            root = self.find(member)
            group_members[root].append(member)
        return group_members

    def __str__(self):
        # print(uf) で、各グループを「代表: メンバー一覧」の形式で表示する。
        return "\n".join(
            f"{root}: {members}"
            for root, members in self.all_group_members().items()
        )

# 使い方の例
# uf = UnionFind(5)  # 0〜4の5要素を作る。最初は全員が別グループ。
#
# uf.union(0, 1)    # 0と1のグループを結合する → {0, 1}
# uf.union(1, 2)    # 1が属するグループに2を加える → {0, 1, 2}
#
# print(uf.same(0, 2))     # 0と2は同じグループ → True
# print(uf.same(0, 3))     # 0と3は別グループ → False
# print(uf.size(1))        # 1が属するグループの要素数 → 3
# print(uf.members(1))     # 1が属するグループの全要素 → [0, 1, 2]
# print(uf.group_count())  # グループは {0, 1, 2}、{3}、{4} の3つ → 3
