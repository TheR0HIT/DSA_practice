class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        l=0
        best=0
        for i in range(len(nums)):
            if nums[i]==1:
                l+=1
            else:
                l-=l
            best=max(best,l)
        return best
        