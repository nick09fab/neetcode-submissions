class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0 #how many times have we seen the val 
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
    
[3,2,2,3]

