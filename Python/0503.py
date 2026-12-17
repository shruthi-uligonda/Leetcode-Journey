# Next Greater Element II

class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack = []
        d = {}
        for i in range(len(nums * 2)):
            index = i % len(nums)
            while stack and nums[index] > nums[stack[-1]]:
                t = stack.pop()
                d[t] = nums[index]
            if i < len(nums):
                stack.append(index)
        while stack:
            t = stack.pop()
            d[t] = -1
        res = []
        for i in range(len(nums)):
            res.append(d.get(i, -1))
        return res
