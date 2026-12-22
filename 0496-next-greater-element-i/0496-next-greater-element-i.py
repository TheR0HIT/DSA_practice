class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        greater = {}   # number -> first bigger number on its right
        stack = []     # waiting room

        for x in nums2:
            while stack and x > stack[-1]:
                greater[stack.pop()] = x
            stack.append(x)

        return [greater.get(x, -1) for x in nums1]