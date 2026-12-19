class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        high,low,total,=0,0,0,
        minlen=float('inf')
        for high in range(len(nums)):
            total +=nums[high]
            
            while total>=target:
                minlen=min(minlen,high -low+1)
                total-=nums[low]
                low+=1

        return 0 if minlen==float('inf') else minlen