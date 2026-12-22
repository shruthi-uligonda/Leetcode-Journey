# Capitalize the Title

class Solution:
    def capitalizeTitle(self, title: str) -> str:
        string = title.split()
        for i in range(len(string)):
            if len(string[i]) < 3:
                string[i] = string[i].lower()
            else:
                string[i] = string[i].capitalize()
        return " ".join(string)
