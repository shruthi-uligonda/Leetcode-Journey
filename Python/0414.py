# Third Maximum Number

class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        s = set(nums)
        if len(s) >= 3:
            thrid_largest = sorted(s)[-3]
            return thrid_largest
        else:
            return max(s)
