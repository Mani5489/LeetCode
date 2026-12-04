class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        f1 = {i: j for i, j in dict(Counter(words1)).items() if j == 1}
        f2 = {i: j for i, j in dict(Counter(words2)).items() if j == 1}
        common = list(set(f1.keys()) & set(f2.keys()))
        return len(common) if common else 0