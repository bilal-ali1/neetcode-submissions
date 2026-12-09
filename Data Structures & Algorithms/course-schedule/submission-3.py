class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # create adjacency list
        # visiting/visited set

        # Build adjacency list
        preReqs = {}
        for i in range(numCourses):
            preReqs[i] = []
        for course, preReq in prerequisites:
            preReqs[course].append(preReq)
        
        visited = set()
        visiting = set()
        ret = []
        def dfs(course):
            if course in visiting:
                return False
            if course in visited:
                return True
            
            visited.add(course)
            visiting.add(course)
            for preReq in preReqs[course]:
                if dfs(preReq) == False:
                    return False
            visiting.remove(course)
            ret.append(course)
            return True
            
            


        for course in range(numCourses):
            if dfs(course) == False:
                return False
        return True
        