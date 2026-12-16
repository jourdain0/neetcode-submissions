class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # Backtracking
        res = []

        def dfs(i, subset):
            if i >= len(nums):
                res.append(subset.copy())
                return
            
            # Include nums[i]
            subset.append(nums[i])
            dfs(i+1, subset)
            subset.pop()

            # Skip nums[i]
            dfs(i+1, subset)
        
        dfs(0, [])
        return res