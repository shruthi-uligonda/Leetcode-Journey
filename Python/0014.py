# Longest Common Prefix

class Solution(object):
    def longestCommonPrefix(self, strs):
        prefix = strs[0]
        for i in strs:
            while not i.startswith(prefix):
                prefix =  prefix[:-1]# Remove the last char if the two words are not same and update it with new prefix (i.e = flow != flower so update pre with flow from flower)
        return prefix        
