class Solution:
    def mostFrequent(self, nums: list[int], key: int) -> int:
        n = []
        for i in range(len(nums)-1):
            if nums[i] == key:
                n.append(nums[i+1])
        return max(dict(Counter(n)).items(), key=lambda x: x[1])[0]