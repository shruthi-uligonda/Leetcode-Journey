# Remove Duplicates from Sorted Array II

class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        left = 0
        count = 1
        for right in range(1,len(nums)):
            if nums[left] == nums[right]:
                count += 1
            else:
                count = 1
            if count <= 2 :
                left += 1
                nums[left] = nums[right]
            
        return left + 1
