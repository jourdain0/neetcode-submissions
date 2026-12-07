class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Use a hash set to keep track of all nums we have encountered so far
        # If the number we are checking is already in the set, then we have a
        # duplicate, otherwise there are no duplicates if we reach the end
        numsSet = set()

        for num in nums:
            if num in numsSet:
                return True
            numsSet.add(num)
        
        return False