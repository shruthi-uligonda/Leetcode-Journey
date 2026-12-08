# Richest Customer wealth

class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        wealth = 0
        for row in accounts:
            m = sum(row)
            wealth = max(wealth, m)
        return wealth
        
