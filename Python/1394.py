# Find Lucky Integer in an Array

class Solution:
    def findLucky(self, arr: list[int]) -> int:
        count = {}
        max_val = float('-inf')
        for num in arr:
            count[num] = count.get(num, 0) + 1

        for key, value in count.items():
            if value == key:
                if value > max_val:
                    max_val = value
        return max_val if max_val != float('-inf') else -1
