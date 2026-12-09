class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # create a graph of nodes labeled 0 to numCourses - 1 (hashmap)
        # map node -> prereqs, and traverse through, adding nodes to the return list
        # if you ever get a cycle, return empty list
        ret = []
        # building adjacency list
        courses = {} # course -> preReq
        for i in range(numCourses):
            courses[i] = []
        for course, prereq in prerequisites:
            courses[course].append(prereq)
        
        visited = set()
        cycle = set()
        def dfs(course):
            if course in cycle:
                return False;
            if course in visited:
                return True
            cycle.add(course)
            for preReq in courses[course]:
                if (dfs(preReq) == False):
                    return False
            cycle.remove(course)
            visited.add(course)
            ret.append(course)
            return True    
        
        for i in range(numCourses):
            if dfs(i) == False:
                return []
        return ret
