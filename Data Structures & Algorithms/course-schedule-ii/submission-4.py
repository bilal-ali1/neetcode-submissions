class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        ret = []
        visited = set()
        visiting = set()
        # build adjacency list
        preReqs = {}
        for i in range(numCourses):
            preReqs[i] = []
        for course, preReq in prerequisites:
            preReqs[course].append(preReq)
        
        def dfs(course):
            if course in visiting:
                return False
            if course in visited:
                return True
            visiting.add(course)
            visited.add(course)
            for preReq in preReqs[course]:
                if dfs(preReq) == False:
                    return False
            visiting.remove(course)
            ret.append(course)
            return True
        
        # run a DFS on all courses. if that course has been previously seen on a different path, 
        # end the run
        for course in preReqs:
            if dfs(course) == False:
                return []
        return ret