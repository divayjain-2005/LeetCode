class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        low = 0
        high = 0
        total = 0
        res= float('inf')
        while high < len(nums):
            total = total +nums[high]
            while total >=target:
                length = high -low+1
                res= min(res,length)
                total -= nums[low]
                low+=1        
            high+=1
        return 0 if res == float('inf') else res
   
        
