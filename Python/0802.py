# Find Eventual Safe States


from collections import deque

class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        V = len(graph)
        
        adjlist = [[] for i in range(V)]
        indegree = [0] * V

        for node in range(V):
            for n in graph[node]:
                adjlist[n].append(node)
                indegree[node] += 1

        queue = deque()
        res = []

        for node in range(V):
            if indegree[node] == 0:
                queue.append(node)

        while queue:
            node = queue.popleft()
            res.append(node)

            for n in adjlist[node]:
                indegree[n] -= 1
                if indegree[n] == 0:
                    queue.append(n)

        return sorted(res)
