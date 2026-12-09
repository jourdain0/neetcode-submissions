class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Use slow and fast pointers, treating the elements in nums
        # as nodes to jump to in the array as they are within [1,n].

        slow = fast = nums[0]

        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]

            if slow == fast:
                break
        
        slow2 = nums[0]
        while slow != slow2:
            slow = nums[slow]
            slow2 = nums[slow2]
        
        return slow