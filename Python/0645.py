# Set Mismatch

class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        n = len(nums)
        dp = [0] * (n + 1)
        duplicates = -1 
        for num in nums:
            if dp[num] == 1:
                duplicate = num
            dp[num] += 1
        value = sum(set(nums))
        expected_sum = n * (n + 1) // 2
        missing = expected_sum - value
        return [duplicate, missing]
