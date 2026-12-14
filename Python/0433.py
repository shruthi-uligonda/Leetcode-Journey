# String Compression

class Solution:
    def compress(self, chars: list[str]) -> int:
        left = 0
        right = 0
        while right < len(chars):
            letter = chars[right]
            count = 0

            while right < len(chars) and chars[right] == letter:
                count += 1
                right += 1
            chars[left] = letter
            left += 1

            if count > 1:
                for c in str(count):
                    chars[left] = c
                    left += 1
        return left
