# Remove Trailing Zeros From a String

class Solution:
    def removeTrailingZeros(self, num: str) -> str:
        return num.rstrip("0")
            
