# First Missing Positive 

class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        n = len(nums) + 1
        dp = [0] * (n + 1)
        for num in nums:
            if 1 <= num <= n:
                dp[num] = 1
        for i in range(1, len(dp)):
            if dp[i] == 0:
                return i
        return n + 1
