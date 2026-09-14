class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result = []
        for i in range(0, len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j = i + 1
            k = len(nums) - 1
            total = -1 * nums[i]

            while j < k:
                s = nums[j] + nums[k]
                if s == total:
                    result.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1

                    while j < len(nums) and nums[j] == nums[j - 1]:
                        j += 1

                    while k >= 0 and nums[k] == nums[k + 1]:
                        k -= 1

                elif s < total:
                    j += 1
                else:
                    k -= 1
        return result

