class Solution:
    def trap(self, height: List[int]) -> int:
        # We will calculate this by finding out the max
        # amount of water one spot can hold, using information
        # about its highest bar (including itself) to its left and right.
        # We will gather this information by setting the maximum bar we've
        # encountered so far by the time we reach the current spot
        # (separated into two arrays for its left and right)
        # We tally this amount to get our answer
        n = len(height)
        maxL = [0] * len(height)
        maxL[0] = height[0]
        maxR = [0] * len(height)
        maxR[n - 1] = height[n - 1]

        for i in range(1, n):
            maxL[i] = max(maxL[i - 1], height[i])
        
        for i in range(n - 2, -1, -1):
            maxR[i] = max(maxR[i + 1], height[i])
        
        res = 0
        for i in range(n):
            res += min(maxL[i], maxR[i]) - height[i]
        
        return res