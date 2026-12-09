# Number of Sub-Arrays of size K and Average Greater than or Equal to Threshold

class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        left = right = sum_val = count = int_count = 0
        while right < len(arr):
            sum_val += arr[right]
            int_count += 1
            if right - left + 1 == k:
                if (sum_val // int_count) >= threshold:
                    count += 1
                sum_val -= arr[left]
                int_count -= 1
                left += 1
            right += 1
        return count
