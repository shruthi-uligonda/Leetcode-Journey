# Lemonade Change

class Solution:
    def lemonadeChange(self, bills: list[int]) -> bool:
        if bills[0] > 5:
            return False
        five = 1
        ten = 0
        for i in range(1, len(bills)):
            if bills[i] > 5:
                if bills[i] == 10:
                    if five == 0:
                        return False
                    five -= 1
                    ten += 1
                else:
                    if ten > 0 and five > 0:
                        ten -= 1
                        five -= 1
                    elif five >= 3:
                        five -= 3
                    else:
                        return False
            else:
                five += 1
        return True
