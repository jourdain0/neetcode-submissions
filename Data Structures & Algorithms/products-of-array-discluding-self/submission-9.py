class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Build the output array in two parts, starting with
        # all elements in output starting at 1
        # Part 1: Initialize a prefix value of 1, and traversing
        # from left to right, set the current element in output
        # to prefix, then multiply prefix by the current element in nums
        # Part 2: Initialize a postfix value of 1, traversing from right
        # to left, multiplying the current element by postfix, then multiplying
        # postfix by the current element in nums.
        # By doing this, we get an output array where output[i] is the product
        # of all elements of nums except nums[i]

        output = [1] * len(nums)

        prefix = 1
        for i in range(len(nums)):
            output[i] = prefix
            prefix *= nums[i]
        
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            output[i] *= postfix
            postfix *= nums[i]
        
        return output