class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Create a hash map for courses and their prereqs, use a visit hash set
        # to keep track of courses we are currently trying to complete
        # If we ever visit a crs already in visit, then there is a loop and it's
        # impossible to take all courses.
        preMap = {i:[] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)
        visit = set()

        def dfs(crs):
            if crs in visit:
                return False
            if preMap[crs] == []:
                return True
            
            visit.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre): return False
                
            preMap[crs] = []
            visit.remove(crs)
            return True
        
        for crs in range(numCourses):
            if not dfs(crs): return False
        
        return True