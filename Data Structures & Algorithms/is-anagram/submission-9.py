class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Use a count array to keep track of number of letters
        # in string s. When traversing string t, subtract the count
        # index of the letter by 1. In the end, we have a valid anagram
        # if all counts are 0, otherwise it is invalid

        # Edge case: differing lengths means its impossible to be an anagram
        if len(s) != len(t):
            return False
        
        count = [0] * 26
        for c in s:
            count[ord(c) - ord('a')] += 1
        
        for c in t:
            count[ord(c) - ord('a')] -= 1
        
        for cnt in count:
            if cnt != 0:
                return False
        
        return True