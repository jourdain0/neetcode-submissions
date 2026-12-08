class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # We use a non-decreasing stack so that when we encounter
        # a bar that is less than the recent item in the stack, we know
        # that recent item can no longer be extended and calculate
        # the largest rectangle it can create. We append the starting
        # index each bar can be at depending on how far back it goes
        # in the stack.

        stack = [] # (idx, height)
        res = 0

        for i, h in enumerate(heights):
            start = i
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                res = max(res, (i - idx) * height)
                start = idx
            stack.append((start, h))
        
        for i, h in stack:
            res = max(res, (len(heights) - i) * h)
        
        return res