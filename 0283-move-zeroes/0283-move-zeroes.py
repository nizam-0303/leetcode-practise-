class Solution(object):
    def moveZeroes(self, nums):
        i=0
        for j in nums:
            if j!=0:
                nums[i]=j
                i+=1

        for k in range(i,len(nums)):
            nums [k]=0
        return nums

        