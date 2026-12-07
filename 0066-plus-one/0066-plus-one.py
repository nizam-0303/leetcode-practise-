class Solution(object):
    def plusOne(self, nums):
        for i in range(len(nums)-1,-1,-1):
            if nums[i]==9:
                nums[i]=0
            else:
                nums[i]+=1
                return nums
        return [1]+nums

        
        