# Squares of a Sorted Array

class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        for i in range(len(nums)):
            nums[i] = nums[i] * nums[i]
        nums_sort = sorted(nums)
        return nums_sort
