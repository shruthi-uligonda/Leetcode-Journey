# Most Common Word

class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        for ch in "!?',;.":
            paragraph = paragraph.replace(ch, " ")
        d = {}
        words = paragraph.lower().split()
        for word in words:
            d[word] = d.get(word, 0) + 1

        max_val = 0
        ans = ""
        for key, value in d.items():
            if value > max_val and key not in banned:
                max_val = value
                ans = key
        return ans
