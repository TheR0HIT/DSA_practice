class Solution(object):
    def getConcatenation(self, nums):
        n = len(nums)
        duplicate = [0] * (2 * n)
        for i in range(n):
            duplicate[i] = duplicate[i + n] = nums[i]
        return duplicate