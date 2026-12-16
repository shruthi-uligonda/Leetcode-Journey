# Largest Numbers at Least Twice of Others

class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        sorted_nums = sorted(nums)
        max_val = sorted_nums[-1]
        for i in range(len(nums)):
            if nums[i] != max_val and 2 * nums[i] > max_val:
                return -1
        return nums.index(max_val)
        
