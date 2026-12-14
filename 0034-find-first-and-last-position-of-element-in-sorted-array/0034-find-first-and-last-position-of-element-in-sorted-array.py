class Solution(object):
    def searchRange(self, nums, target):
        def find_bound(is_first):
            low, high = 0, len(nums) - 1
            bound = -1
            while low <= high:
                mid = low + (high - low) // 2
                if nums[mid] == target:
                    bound = mid
                    if is_first:
                        high = mid - 1 
                    else:
                        low = mid + 1   
                elif nums[mid] < target:
                    low = mid + 1
                else:
                    high = mid - 1
            return bound
        first = find_bound(True)
        if first == -1:
            return [-1, -1]
        last = find_bound(False)
        return [first, last]