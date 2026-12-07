class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Traverse array left to right, looking into a dictionary
        # if the target minus the number we are currently looking
        # at is one we've already encountered, thus having our pair.
        # If not, then we add our current number and its index to
        # the dictionary. We are guaranteed to find the one pair.

        numNeeded = {}

        for i, num in enumerate(nums):
            if target - num in numNeeded:
                return [numNeeded[target - num], i]
            numNeeded[num] = i