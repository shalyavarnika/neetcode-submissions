class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        schedule = [ [] for i in range(numCourses)]
        indegree = [0]*numCourses
        vis = [0]*numCourses
        for dest, src in prerequisites:
            schedule[src].append(dest)
            indegree[dest] += 1

        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)

        order = []
        while q:
            node = q.popleft()
            vis[node] = 1
            order.append(node)
            for nbr in schedule[node]:
                indegree[nbr] -= 1
                if vis[nbr] == 0 and indegree[nbr] == 0:
                    q.append(nbr)
        
        if len(order) == numCourses:
            return order
        
        return []
