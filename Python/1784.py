# Check if Binary String Has at Most One Segment of Ones

class Solution:
    def checkOnesSegment(self, s: str) -> bool:
        for i in range(len(s) - 1):
            if s[i] == '0' and s[i + 1] == '1':
                return False
        return True
