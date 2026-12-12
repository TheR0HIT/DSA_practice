class Solution(object):
    def sortedSquares(self, nums):
        result=[0]*len(nums)
        left,right=0,len(nums)-1
        for pos in range(len(nums)-1,-1,-1):
            if nums[left]**2<nums[right]**2:
                result[pos]=nums[right]**2
                right-=1
            else:
                result[pos]=nums[left]**2
                left+=1
                
        return result
        