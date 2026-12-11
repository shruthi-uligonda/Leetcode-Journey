# Number of Segment in a String

class Solution:
    def countSegments(self, s: str) -> int:
        res = s.split()
        return len(res)
