# First Letter to Appear Twice

class Solution:
    def repeatedCharacter(self, s: str) -> str:
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
            if count[ch] == 2:
                return ch
        return -1
