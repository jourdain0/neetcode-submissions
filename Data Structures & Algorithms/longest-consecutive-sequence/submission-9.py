class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Use a hash set to gather all the unique elements
        # in nums and take advantage of this hash set to
        # check if the number we are checking doesn't have
        # a numbers that's 1 less than it, meaning it can
        # be the start of a sequence. Then, check length
        # we can have with this sequence.

        numsSet = set(nums)
        longest = 0

        for num in numsSet:
            if num - 1 in numsSet:
                continue
            length = 1
            while num + length in numsSet:
                length += 1
            longest = max(longest, length)

        return longest