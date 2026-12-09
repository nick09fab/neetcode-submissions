class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        ans.extend(nums)
        ans.extend(nums)
        return ans

        





"""
Arr nums [] len n 
Create Arr ans [] len 2n 
ans[i] == nums[i]




"""