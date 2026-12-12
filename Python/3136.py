# Valid Word

class Solution:
    def isValid(self, word: str) -> bool:
        n = len(word)
        if n < 3:
            return False
        vowels = "AEIOUaeiou"
        has_vowels = False
        has_consonant = False
        
        for ch in word:
            if not ch.isalnum():
                return False
            if ch in vowels:
                has_vowels = True
            elif ch.isalpha():
                has_consonant = True
        return has_vowels and has_consonant
