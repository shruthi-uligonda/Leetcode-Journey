# Longest Substring Without Repeating Characters

class Solution(object):
    def lengthOfLongestSubstring(self, s):
        new_arr = set()
        count = 0
        left = 0
        right = 0
        while right < len(s):
            if s[right] not in new_arr:
                new_arr.add(s[right])
                count += max(count, right - left + 1)
                right += 1
            else:
                new_arr.remove(s[left])
                left += 1
        return count

'''
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = max_len =0
        seen = set()
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right]) 
            max_len = max(max_len, right - left + 1)
        return max_len
'''


'''
class Solution(object):
    def lengthOfLongestSubstring(self, s):
        d = {}
        left = 0
        ans = 0
        for right in range(len(s)):
            if s[right] in d and d[s[right]] >= left:
                left =d[s[right]]+1
            d[s[right]] = right
            ans = max(ans, right - left + 1)
        return ans 
'''
