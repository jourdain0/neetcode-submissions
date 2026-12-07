class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # We can use a size-changing sliding window and keep
        # track of the characters in our window with a count array (also 
        # keeping track of the character with the highest frequency).
        # We know if we need to shrink our window if the size of our
        # window minus the character with the highest frequency exceeds
        # k. We check for the longest window after validating our window.

        l, r = 0, 0
        maxC, res = 0, 0
        count = [0] * 26

        while r < len(s):
            count[ord(s[r]) - ord('A')] += 1
            maxC = max(maxC, count[ord(s[r]) - ord('A')])

            while (r - l + 1) - maxC > k:
                count[ord(s[l]) - ord('A')] -= 1
                l += 1
            
            res = max(res, r - l + 1)
            r += 1
        
        return res