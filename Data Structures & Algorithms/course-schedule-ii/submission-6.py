class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Use a hash map again for courses and their prereqs, keep a cycle
        # hash set for courses we're currently trying to complete, a visit
        # set for courses we've already completed and added to res. If
        # we return false during dfs, then we encountered a cycle and
        # can't complete all courses.
        preMap = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        cycle, visit = set(), set()
        res = []

        def dfs(crs):
            if crs in cycle:
                return False
            if crs in visit:
                return True
            
            cycle.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre): return False
            
            cycle.remove(crs)
            res.append(crs)
            visit.add(crs)
            return True
        
        for crs in range(numCourses):
            if not dfs(crs): return []
        
        return res