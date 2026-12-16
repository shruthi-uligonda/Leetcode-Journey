# Backspace String Compare

class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        s1 = []
        t1 = []

        for i in range(len(s)):
            if s[i] == '#':
                if len(s1) > 0:
                    s1.pop()
            else:
                s1.append(s[i])
        
        for i in range(len(t)):
            if t[i] == '#':
                if len(t1) > 0:
                    t1.pop()
            else:
                t1.append(t[i])
        return s1 == t1
