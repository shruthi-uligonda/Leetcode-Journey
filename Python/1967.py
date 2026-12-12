# Number of Strings that Appear as Substring in Word

class Solution:
    def numOfStrings(self, patterns: list[str], word: str) -> int:
        count = 0
        for w in patterns:
            if w in word:
                count += 1
        return count
