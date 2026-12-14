class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Use binary search and use information about the elements at the
        # left, right, and middle pointer to know which way we should search
        # If nums[l] is ever nums[r], we know we can terminate with nums[l]
        # as the minimum.
        
        l, r = 0, len(nums) - 1
        res = nums[l]

        while l <= r:
            if nums[l] <= nums[r]:
                res = min(res, nums[l])
                break
            
            m = (l + r) // 2
            res = min(res, nums[m])

            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1
            
        
        return res