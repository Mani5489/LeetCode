class Solution:
    def divideArray(self, nums: list[int]) -> bool:
        return all(y % 2 == 0 for x, y in dict(Counter(nums)).items())