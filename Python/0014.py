# Longest Common Prefix

class Solution(object):
    def longestCommonPrefix(self, strs):
        prefix = strs[0]
        for i in strs:
            while not i.startswith(prefix):
                prefix =  prefix[:-1]# Remove the last char if the two words are not same and update it with new prefix (i.e = flow != flower so update pre with flow from flower)
        return prefix        


# Method - 2

class Solution(object):
    def longestCommonPrefix(self, strs):
        target = strs[0]
        l = []
        for i in target:
            l.append(i)
            ch = "".join(l)
            flag = 1       
            for j in range(1, len(strs)):
                if not strs[j].startswith(ch):
                    flag = 0
                    break
            if flag == 0:
                l.pop()
                return "".join(l)
        return "".join(l)
