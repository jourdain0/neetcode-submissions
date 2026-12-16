class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Backtracking, keeping track of total and included numbers
        # Will need to sort so that we properly skip duplicates
        res = []
        candidates.sort()

        def dfs(i, curr, total):
            if total == target:
                res.append(curr.copy())
                return
            if i >= len(candidates) or total > target:
                return
            
            # Include candidates[i]
            curr.append(candidates[i])
            dfs(i+1, curr, total + candidates[i])
            curr.pop()

            # Skip candidates[i] (and thus all dups)
            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i += 1
            dfs(i+1, curr, total)
        
        dfs(0, [], 0)
        return res