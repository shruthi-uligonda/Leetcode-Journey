# Difference Between Element Sum and Digit Sum of an Array

class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        element_sum = sum(nums)
        digit_sum = 0

        for num in nums:
            while num > 0:
                rem = num % 10
                digit_sum += rem
                num //= 10
        return (element_sum - digit_sum)
