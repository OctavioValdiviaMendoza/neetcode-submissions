class Solution:
    def findMin(self, nums: List[int]) -> int:
        if not nums:
            return nums
        if len(nums) == 1:
            return nums[0]
        l = 0
        r = len(nums) - 1
        minimum = float('inf')

        while l <= r:
            if nums[l] < nums[r]:
                minimum = min(nums[l],minimum)
                return minimum
            m = (l + r) // 2
            minimum = min(minimum, nums[m])
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1
            
        return minimum


        