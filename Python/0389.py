# Find The Difference

class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        res = 0     # XOR function works only on integer not string 
        for ch in s + t:
            res ^= ord(ch)
        return chr(res)
