# Course Schedule

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        adjlist = [[] * numCourses for i in range(numCourses)]

        for a,b in prerequisites:
            adjlist[b].append(a)
        
        indegree = [0] * numCourses

        for node in adjlist:
            for n in node:
                indegree[n] += 1

        queue = []
        for node in range(numCourses):
            if indegree[node] == 0:
                queue.append(node)

        count = 0
        while queue:
            cur = queue.pop()
            count += 1

            for n in adjlist[cur]:
                indegree[n] -= 1

                if indegree[n] == 0:
                    queue.append(n)

        return count == numCourses
