class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # As we traverse the array, we can use a stack that only
        # appends non-increasing temperatures and their indicies
        # so that when we do encounter a warmer temperature, we know
        # which temperatures it will affect going in stack order

        stack = [] # (ind, temp)
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            while stack and stack[-1][1] < t:
                stackInd, stackTemp = stack.pop()
                res[stackInd] = i - stackInd
            stack.append((i, t))
        
        return res