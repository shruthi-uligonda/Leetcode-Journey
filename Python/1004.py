# Max Consecutive Ones III

class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = count = max_count = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                count += 1
            while count > k:
                if nums[left] == 0:
                    count -= 1
                left += 1
            length = right - left + 1
            max_count = max(max_count, length)
        return max_count
