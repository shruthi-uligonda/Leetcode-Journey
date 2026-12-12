# Strong Password Checker II

class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        special_char = "!@#$%^&*()-+"
        n = len(password)
        if n < 8:
            return False
        upper = False
        lower = False
        digit = False
        special = False
        for i in range(n):
            ch = password[i]
            if i > 0 and ch == password[i - 1]:
                return False
            if ch.isupper():
                upper = True
            elif ch.islower():
                lower = True
            elif ch in special_char:
                special = True
            elif ch.isnumeric():
                digit = True
        return upper and lower and special and digit
