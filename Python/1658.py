# Minimum Operations to Reduce X to Zero

class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums) - x
        if target < 0:
            return -1
        if target == 0:
            return len(nums)
        left = curr_sum = 0
        max_len = -1
        for i in range(len(nums)):
            curr_sum += nums[i]
            while curr_sum > target and left <= i:
                curr_sum -= nums[left]
                left += 1
            if curr_sum == target:
                max_len = max(max_len, i - left + 1)
        return -1 if max_len == -1 else len(nums) - max_len
