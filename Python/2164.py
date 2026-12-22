# Sort Even and Odd Indices Independently


class Solution:
    def sortEvenOdd(self, nums: list[int]) -> list[int]:
        evens = []
        odds = []

        for i in range(len(nums)):
            if i % 2 == 0:
                evens.append(nums[i])
            else:
                odds.append(nums[i])

        evens.sort()
        odds.sort(reverse = True)

        res = [0] * len(nums)
        even_idx = 0
        odd_idx = 1
        for val in evens:
            res[even_idx] = val
            even_idx += 2
        for val in odds:
            res[odd_idx] = val
            odd_idx += 2
        return res
