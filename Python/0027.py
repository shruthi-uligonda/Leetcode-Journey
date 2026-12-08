# LeetCode 0027 - Remove Element

class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        i = 0
        for j in nums:
            if j != val:
                nums[i] = j
                i += 1
        for k in range(i, len(nums)):
            nums[k] = "_"

        return i

        
'''
class Solution:
    def removeElement(self, nums: list[int], val: int) -> int:
        k = 0
        for num in nums:
            if num != val:
                nums[k] = num
                k += 1
        return k
        '''
