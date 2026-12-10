class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Similar to last problem, but this time in the backtracking
        # algorithm we make sure we only include each element once if
        # we decide to include it. Will have to make sure we skip dups
        candidates.sort()
        res = []

        def dfs(i, curr, total):
            if total == target:
                res.append(curr.copy())
                return
            if total > target or i >= len(candidates):
                return
            
            # Include nums[i]
            curr.append(candidates[i])
            dfs(i+1, curr, total + candidates[i])
            curr.pop()

            # Skip nums[i]
            while i < len(candidates) - 1 and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i+1, curr, total)
        
        dfs(0, [], 0)
        return res