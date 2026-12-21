# Maximum Count of Positive integers and Negative integers

class Solution:
    def maximumCount(self, nums: list[int]) -> int:
        neg_count = 0
        pos_count = 0

        for i in range(len(nums)):
            if nums[i] < 0:
                neg_count += 1
            elif nums[i] > 0:
                pos_count += 1
            else:
                continue
        return max(neg_count, pos_count)
