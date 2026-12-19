class Solution:


    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        schedules = [ [] for _ in range(numCourses)]
        for dest, src in prerequisites:
            schedules[src].append(dest)

        print(schedules)
        vis = [False]*numCourses
        recStack = [False]*numCourses

        def isCycle(curr):
            vis[curr] = True
            recStack[curr] = True
            for nbr in schedules[curr]:
                if vis[nbr] == True and recStack[nbr] == True:
                    return True
                elif vis[nbr] == True:
                    continue
                
                if isCycle(nbr):
                    return True

            recStack[curr] = False
            return False

        for i in range(numCourses):
            if vis[i] == False:
                if isCycle(i):
                    return False

        return True
"""
        2->1->0

"""