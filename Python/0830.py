# Positions of Large Groups

class Solution:
    def largeGroupPositions(self, s: str) -> list[list[int]]:
        res = []
        start = end = 0
        while end < len(s):
            while end < len(s) and s[start] == s[end]:
                end += 1
            if end - start >= 3:
                res.append([start, end - 1])
            start = end
        return res
