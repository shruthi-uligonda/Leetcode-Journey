# Longest Repeating Character Replacement 

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = max_len = 0
        freq = {}
        for right in range(len(s)):
            if s[right] not in freq:
                freq[s[right]] = 1
            else:
                freq[s[right]] +=   1
            while (right - left + 1) - max(freq.values()) > k:
                freq[s[left]] -= 1
                left += 1
            length = right - left + 1
            max_len = max(max_len, length)
        return max_len
