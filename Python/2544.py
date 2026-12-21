# Alternate Digit Sum

class Solution:
    def alternateDigitSum(self, n: int) -> int:
        l = list(map(int, str(n)))
        even_sum = odd_sum = 0
        for i in range(len(l)):
            if i % 2 == 0:
                even_sum += l[i]
            else:
                odd_sum += l[i]
        return (even_sum - odd_sum)
