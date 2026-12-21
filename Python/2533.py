# Separate the Digits in an Array

class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        new_list = []

        for num in nums:
            for ch in str(num):
                new_list.append(int(ch))
        return new_list
