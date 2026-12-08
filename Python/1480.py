# Running Sum of 1D Array

class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        sum_val = 0
        result = []
        for num in nums:
            sum_val += num
            result.append(sum_val)
        return result
