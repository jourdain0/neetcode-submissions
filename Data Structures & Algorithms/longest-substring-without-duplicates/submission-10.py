class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # We can utilize a size-changing sliding window and
        # a hash set to keep track of the current substring and
        # make sure it has no duplicates. When we encounter a character
        # that is already in our window (hash set), then we shrink the window
        # until we can add that character.

        l, r = 0, 0
        window = set()
        res = 0

        while r < len(s):
            while s[r] in window:
                window.remove(s[l])
                l += 1
            window.add(s[r])
            res = max(res, r - l + 1)
            r += 1
        
        return res