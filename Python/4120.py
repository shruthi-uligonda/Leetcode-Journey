# Count Dominant Elements


class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        sum_val = sum(nums)
        count = 0
        if len(nums) == 1:
            return 1
        for i in range(len(nums)):
            if i == 0:
                if nums[i] >= nums[i + 1]:
                    count += 1
            elif i == len(nums) - 1:
                if nums[i] >= nums[i - 1]:
                    count += 1
            else:
                average = (nums[i - 1] + nums[i + 1]) / 2
                if nums[i] >= average:
                    count += 1
        return count
