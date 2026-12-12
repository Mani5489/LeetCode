class Solution:
    def countPoints(self, rings: str) -> int:
        ring = {i: set() for i in range(10)}
        color = ['B', 'R', 'G']
        i = 0
        while i + 1 < len(rings):
            c, r = rings[i:i + 2][0], rings[i:i + 2][1]
            if int(r) in ring and c in color:
                ring[int(r)].add(c)
            i += 2
        # print(ring)
        c = 0
        for i, j in ring.items():
            if len(j) == 3:
                c += 1
        return c