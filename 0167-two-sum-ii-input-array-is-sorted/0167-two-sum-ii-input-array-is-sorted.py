class Solution(object):
    def twoSum(self, nums, t):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        left=0
        right=len(nums)-1
        while left<right:
            tem=nums[left]+nums[right]
            if tem == t: return [left+1,right+1]
            elif tem <t: left+=1 
            else : right-=1

        

        