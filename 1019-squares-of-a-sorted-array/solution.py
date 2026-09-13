class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        a = []
        b = []
        for i in range(0, len(nums)):
            if nums[i] >= 0:
                b.append(nums[i])
            else:
                a.append(nums[i])

        if not a:
            for i in range(0, len(b)):
                nums[i] **= 2
            return nums

        elif not b:
            for i in range(0, len(a)):
                nums[i] **= 2
            nums.reverse()
            return nums
        
        else:
            for i in range(0, len(a)):
                a[i] **= 2
            for i in range(0, len(b)):
                b[i] **= 2
            a.reverse()
            i = n = j = 0
            while i < len(a) and j < len(b):
                if a[i] < b[j]:
                    nums[n] = a[i]
                    n += 1
                    i += 1
                else:
                    nums[n] = b[j]
                    n += 1
                    j += 1
                    
            while i < len(a):
                nums[n] = a[i]
                n += 1
                i += 1
            
            while j < len(b):
                nums[n] = b[j]
                n += 1
                j += 1
            
            return nums
