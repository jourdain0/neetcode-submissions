class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Use two pointers, taking the amount of water
        # each container can have at each iteration, and
        # moving the pointer with the lower bar inwards
        # to maximize the amount of water the next container
        # can have
        l, r = 0, len(heights) - 1
        maxAmount = 0

        while l < r:
            currAmount = (r - l) * min(heights[l], heights[r])
            maxAmount = max(maxAmount, currAmount)
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1
        
        return maxAmount