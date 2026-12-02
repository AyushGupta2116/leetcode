
class Solution:
    def smallestStringWithSwaps(self, s, pairs):

        n = len(s)
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            pa = find(a)
            pb = find(b)

            if pa != pb:
                parent[pa] = pb

        # Connect indices
        for a, b in pairs:
            union(a, b)

        # Make groups
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Sort each group
        for root in groups:
            groups[root].sort(reverse=True)

        # Build smallest string
        ans = []

        for i in range(n):
            root = find(i)
            ans.append(groups[root].pop())

        return "".join(ans)

        