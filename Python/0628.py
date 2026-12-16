# Maximum Product of Three Numbers

class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        sorted_nums = sorted(nums)
        product = 1
        for i in range(len(sorted_nums) - 1, len(sorted_nums) - 4, -1):
            product *= sorted_nums[i]
        return max(product, sorted_nums[0] * sorted_nums[1] * sorted_nums[-1])
