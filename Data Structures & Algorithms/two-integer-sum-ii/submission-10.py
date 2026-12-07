class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # We can use two pointers as this is a sorted array
        # Incrementing the left pointer if we are less than the target
        # and decrementing the right pointer if we are higher than the target
        # This guaranttes to bring us to the one valid solution.

        l, r = 0, len(numbers) - 1

        while l < r:
            total = numbers[l] + numbers[r]
            if total < target:
                l += 1
            elif total > target:
                r -= 1
            else:
                return [l+1, r+1]