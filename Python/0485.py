# Max Consecutive Ones

class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        maximum = 0
        for i in nums:
            if i == 0:
                count = 0
            else:
                count += 1
            maximum = max(maximum, count)
        return maximum
