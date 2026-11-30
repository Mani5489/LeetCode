class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for i in arr:
            freq[i] = freq.get(i, 0) + 1
        freq = {k: v for k, v in freq.items() if v == 1}
        return list(freq.keys())[k-1] if len(freq) >= k else ''