class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Backtracking with each possible character a digit could be
        # This solution also only transform the final combination into a
        # string at the end to be faster.
        if not digits:
            return []
        digitToChar = {"2": "abc", "3": "def", "4": "ghi",
                       "5": "jkl", "6": "mno", "7": "pqrs",
                       "8": "tuv", "9": "wxyz"}
        res = []

        def dfs(i, curStr):
            if i >= len(digits):
                res.append("".join(curStr))
                return
            
            for c in digitToChar[digits[i]]:
                curStr.append(c)
                dfs(i+1, curStr)
                curStr.pop()
        
        dfs(0, [])
        return res