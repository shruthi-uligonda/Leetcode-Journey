# Minimum Value of Merged Integers

class Solution:
    def minMergedInteger(self, nums: list[int]) -> int:
        string_arr = [str(num) for num in nums]
        res = []
        for i in range(0, len(string_arr), 2):
            merged = int(string_arr[i] + string_arr[i + 1])
            res.append(merged)
        return min(res)
