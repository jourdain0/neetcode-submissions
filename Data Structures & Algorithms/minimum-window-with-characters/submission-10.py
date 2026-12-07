class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Use two variables, have and need, where have keeps
        # track of the characters whose frequencies we have already
        # met in s, and need is the total number of characters we need
        # to meet found in t. We will also use a slizing window and hash
        # maps.

        l = r = 0
        mapS, mapT = {}, {}
        res, resLen = [-1, -1], float('inf')

        for c in t:
            mapT[c] = 1 + mapT.get(c, 0)

        have, need = 0, len(mapT)

        while r < len(s):
            c = s[r]
            mapS[c] = 1 + mapS.get(c, 0)
            if c in mapT and mapS[c] == mapT[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1
                
                c = s[l]
                mapS[c] -= 1
                l += 1
                if c in mapT and mapS[c] < mapT[c]:
                    have -= 1
            r += 1
        
        l, r = res
        return s[l:r+1] if resLen != float('inf') else ""