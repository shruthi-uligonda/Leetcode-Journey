# Score of a String

class Solution:
    def scoreOfString(self, s: str) -> int:
        score = 0
        result = []
        for i in range(len(s)):
            ascii_value = ord(s[i])
            result.append(ascii_value)
        
        for i in range(len(result) - 1):
            score += abs(result[i] - result[i + 1])
        return score
