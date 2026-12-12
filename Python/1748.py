# Sum of Unique Elements

class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        count = {}
        sum_val = 0
        for num in nums:
            count[num] = count.get(num, 0) + 1
        
        for num, freq in count.items():
            if freq == 1:
                sum_val += num
            else:
                continue
        return sum_val
