# Course Schedule II


class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:
        adjlist = [[] * numCourses for i in range(numCourses)]

        for a, b in prerequisites:
            adjlist[b].append(a)

        indegree = [0] * numCourses

        for node in adjlist:
            for n in node:
                indegree[n] += 1
        
        queue = []
        for node in range(numCourses):
            if indegree[node] == 0:
                queue.append(node)
                
        res = []
        while queue:
            cur = queue.pop(0)
            res.append(cur)

            for n in adjlist[cur]:
                indegree[n] -= 1
                if indegree[n] == 0:
                    queue.append(n)
        
        if len(res) == numCourses:
            return res
        return []
