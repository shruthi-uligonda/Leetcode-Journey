# Intersection of Two Arrays

class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        set1 = set(nums1)
        seen = set()
        for num in nums2:
            if num in set1:
                seen.add(num)
        return list(seen)
