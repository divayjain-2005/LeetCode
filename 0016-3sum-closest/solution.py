# triplet close to target
class Solution:
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        result_sum = 0
        min_diff = float("inf")
        for i in range(0, len(nums) - 2):
            j = i + 1
            k = len(nums) - 1
            while j < k:
                total = nums[i] + nums[j] + nums[k]
                diff = abs(total - target)
                if min_diff > diff:
                    min_diff = diff
                    result_sum = total
                if total == target :
                   return result_sum 
                elif total <target :
                    j += 1
                else:
                    k -= 1
        return result_sum
