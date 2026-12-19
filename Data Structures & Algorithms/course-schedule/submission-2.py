class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        schedules = [ [] for _ in range(numCourses)];
        indegree = [0]*numCourses
        for dest, src in prerequisites:
            schedules[src].append(dest)
            indegree[dest] += 1

        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        finished_courses = 0
        while q:
            node = q.popleft()
            finished_courses += 1
            for nbr in schedules[node]:
                indegree[nbr] -= 1
                if indegree[nbr] == 0:
                    q.append(nbr)

        return finished_courses == numCourses
