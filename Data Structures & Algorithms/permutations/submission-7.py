class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # Build each permutation from bottom up. For each num, insert it
        # in each position of the perms we already have, which will give us
        # all the possible perms of nums in the end.
        perms = [[]]

        for num in nums:
            new_perms = []
            for p in perms:
                for i in range(len(p) + 1):
                    p_copy = p.copy()
                    p_copy.insert(i, num)
                    new_perms.append(p_copy)
            perms = new_perms
        
        return perms