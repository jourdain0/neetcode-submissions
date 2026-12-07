class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # We can use a size-fixed sliding window to check for
        # permutations of s1 in s2. We will also utilize two
        # count arrays and check at each iteration if they are
        # equal, if so then the permutation exists, otherwise not
        
        # Edge case: if len(s1) > len(s2), it's impossible to have
        # a permutation of s1 in s2
        if len(s1) > len(s2):
            return False
        
        s1Count, s2Count = [0] * 26, [0] * 26
        l = r = 0

        while r < len(s1):
            s1Count[ord(s1[r]) - ord('a')] += 1
            s2Count[ord(s2[r]) - ord('a')] += 1
            r += 1
        
        while r < len(s2):
            if s1Count == s2Count:
                return True
            
            s2Count[ord(s2[r]) - ord('a')] += 1
            r += 1
            s2Count[ord(s2[l]) - ord('a')] -= 1
            l += 1
        
        return s1Count == s2Count