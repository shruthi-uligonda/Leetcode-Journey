# Minimum Index Sum of Two Lists

class Solution:
    def findRestaurant(self, list1: list[str], list2: list[str]) -> list[str]:
        min_val = float('inf')
        res = []
        for i in range(len(list1)):
            for j in range(len(list2)):
                if list1[i] == list2[j]:
                    value = i + j 
                    if value < min_val:
                        min_val = value
                        res = [list1[i]]
                    elif value == min_val:
                        res.append(list1[i])
        return res
