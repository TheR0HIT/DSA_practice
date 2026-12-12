class Solution(object):
    def maxArea(self, height):
        left, right = 0, len(height) - 1
        best = 0
        while left < right:
            width = right - left
            min_height = min(height[left], height[right])
            area = width * min_height
            if area > best:
                best = area
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return best