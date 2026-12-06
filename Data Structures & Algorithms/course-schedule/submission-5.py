from collections import defaultdict 

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        # initialize make an adjaceny list 
        # Go through dfs, for all the courses 
            # check if cycle or if possible, make sure once you go through it,    marked as visited, if we go again and it is visited we see there is a cycle 

            # what is time complexity: (course + prereqs)

        courselist = defaultdict(list)

        for course, prereq in prerequisites: 
            courselist[course].append(prereq)

        visited = set()

        def dfs(course):   # where should we have visited 

            if course in visited: 
                return False 

            if courselist[course] == []: 
                return True 

            visited.add(course)

            prereqlist = courselist[course]

            for prereq in prereqlist: 
                if dfs(prereq) == False: 
                    return False 
                
            visited.remove(course)
            courselist[course] = []
            return True 

            # iterate through all preques needed and iterate through that going as a 


        for course in range(numCourses):  # the course are the same as the indices since we know there are this manhy amount of course
            if dfs(course) != True: 
                return False 

        return True 
                

            








        


