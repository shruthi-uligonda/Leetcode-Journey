# First Unique Even Element

class Solution:
    def firstUniqueEven(self, nums: list[int]) -> int:
        dp = [0] * (max(nums) + 1)
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                dp[nums[i]] += 1
        
        for i in range(len(nums)):
            if nums[i] % 2 == 0 and dp[nums[i]] == 1:
                return nums[i]
        return -1
