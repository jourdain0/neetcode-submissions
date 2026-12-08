class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Use binary search and try to use information about the
        # middle, left, right, and target to determine which side
        # we need to go in the search to find the target if it exists

        l, r = 0, len(nums) - 1

        while l <= r:
            m = (l + r) // 2

            if nums[m] == target:
                return m
            
            # left side is sorted
            if nums[m] >= nums[l]:
                if nums[l] <= target <= nums[m]:
                    r = m - 1
                else:
                    l = m + 1
            # right side is sorted
            else:
                if nums[m] <= target <= nums[r]:
                    l = m + 1
                else:
                    r = m - 1
        
        return -1