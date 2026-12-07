class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = 0
        final_max_ones = 0

        if not nums: return 0 # zero list 
        if len(nums) == 1: # single value 
            return nums[0]

        for val in nums: #O(N)
            if val == 1:
                max_ones += 1
            else:
                max_ones = 0 
            if max_ones > final_max_ones:
                final_max_ones = max_ones # new max

        return final_max_ones