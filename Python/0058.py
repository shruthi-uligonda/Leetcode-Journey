# Length of the Last Word

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        res = s.split()
        return len(res[-1])
        
