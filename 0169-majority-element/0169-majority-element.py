from collections import Counter
class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        s = Counter(nums)
        for num in nums:
            if s[num] > len(nums) // 2:
                return num 
        