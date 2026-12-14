# Defuse the Bomb

class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        n = len(code)
        res = [0] * n
        if k == 0:
            return res
        for i in range(n):
            total = 0
            if k > 0:
                for step in range(1, k + 1):
                    total += code[(i + step) % n]
            else:
                for step in range(1, -k + 1):
                    total += code[(i - step) % n]
            res[i] = total
        return res
