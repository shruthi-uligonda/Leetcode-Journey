# Excel Sheet Column Number

class Solution:
    def convertToTitle(self, columnNumber: int) -> str:

        string = ""
        while columnNumber > 0:
            columnNumber-=1
            rem = columnNumber % 26
            string = chr(rem + 65)+string
            columnNumber //= 26
        
        return string
