# Remove Duplicates from Sorted Array

class Solution(object):
    def removeDuplicates(self, nums):
        left = 0
        for right in range(len(nums)):
            if nums[left] != nums[right]:
                left += 1
                nums[left] = nums[right]
        return left + 1
        
