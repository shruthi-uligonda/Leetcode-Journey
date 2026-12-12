# Shuffle String

class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        size = len(s)
        result = [""] * size
        for i in range(size):
            result[indices[i]] = s[i]
        return "".join(result)
