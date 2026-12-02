class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        w1 = dict(Counter(word1))
        w2 = dict(Counter(word2))
        common = list(w1.keys() | w2.keys())
        diff = []
        for i in common:
            diff.append(abs(w1.get(i, 0) - w2.get(i, 0)))
        return all(i < 4 for i in diff)
