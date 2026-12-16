# Keyboard Row

class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        d = {1:"qwertyuiop", 2:"asdfghjkl", 3:"zxcvbnm"}
        res = []
        for word in words:
            w = word.lower()
            row = None
            for val in d.values():
                if w[0] in val:
                    row = val
                    break
            if row and all(ch in row for ch in w):
                res.append(word)
        return res
