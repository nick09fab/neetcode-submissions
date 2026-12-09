class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        ans = []
        for i in range(2):
            for n in nums:
                ans.append(n)
        
        return ans

        





"""
Arr nums [] len n 
Create Arr ans [] len 2n 
ans[i] == nums[i]




"""