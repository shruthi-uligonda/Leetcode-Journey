# Trapping Rain Water

class Solution:
    def trap(self, height: list[int]) -> int:
        left = 0
        right = len(height) - 1
        left_max = right_max = water = 0
        while left < right:
            if height [left] < height[right]:
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    water += left_max - height[left]
                left += 1
            else:
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    water += right_max - height[right]
                right -= 1
        return water



'''class Solution:
    def trap(self, height: list[int]) -> int:
        stack = []
        water = 0

        for i in range(len(height)):
            while stack and height[i] > height[stack[-1]]:
                cur = stack.pop()
                if not stack:
                    break
                width = i - stack[-1] -1
                h = min(height[i], height[stack[-1]]) - height[cur]

                water += width * h

            stack.append(i)
        return water'''
