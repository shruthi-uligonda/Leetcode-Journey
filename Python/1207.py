# Unique Number of Occurrences

class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count = {}
        for ch in arr:
            count[ch] = count.get(ch, 0) + 1

        seen_frequencies = set()
        for freq in count.values():
            if freq in seen_frequencies:
                return False
            seen_frequencies.add(freq)
        return True
