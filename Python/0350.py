# Intersection of Two Arrays II

class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        res = []
        for num in nums2:
            if num in nums1:
                res.append(num)
                nums1.remove(num)
        return res
