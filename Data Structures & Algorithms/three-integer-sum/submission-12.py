class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # Can break this down as a two sum problem, where
        # we sort the given array to get all the negatives
        # to the left as we will need them to possibly get 0.
        # We will use two sum to find the values that equal
        # the positive of the negative number

        nums.sort()
        res = []

        for i, a in enumerate(nums):
            if a > 0:
                break
            if i > 0 and nums[i - 1] == a:
                continue
            l, r = i+1, len(nums) - 1

            while l < r:
                total = a + nums[l] + nums[r]
                if total < 0:
                    l += 1
                elif total > 0:
                    r -= 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    while l < r and nums[l - 1] == nums[l]:
                        l += 1
            
        return res