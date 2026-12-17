'''
input -> int arr target
output -> index of target in arr, if not in arr return -1

l,r m = 0, len(nums) - 1, m = l + r //2

preform binary search:
    middle > nums[l] -> in order check if target is less than middle and greater or equal to nums[l]:
        move middle pointer to l - 1
    middle < nums[l] -> if taget is greater than middle search right if not search left

    if middle == target return taget


'''
        


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1
        l,r = 0, len(nums) - 1
        max_l = len(nums) - 1

        while l <= r:
            m = (l + r) // 2

            if nums[m] == target:
                return m
            if nums[l] == target:
                return l
            if nums[r] == target:
                 return r
            if nums[m] >= nums[l]:
                if target > nums[l] and target < nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            else:
                if target >= nums[l] or  target <= nums[m] and  m < max_l:
                    r = m - 1
                else:
                    l = m + 1



        return -1 

        