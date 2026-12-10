# Container With Water

class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = max_area = 0
        right = len(height) - 1
        while left < right:
            width = right - left
            h = min(height[right], height[left])
            area = width * h
            max_area = max(area, max_area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area
