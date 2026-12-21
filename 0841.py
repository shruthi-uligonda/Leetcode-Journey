# Keys and Rooms

class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        n = len(rooms)
        visited = [False] * n
        self.dfs(visited, rooms, 0)

        for i in range(n):
            if not visited[i]:
                return False
        return True

    def dfs(self, visited, adjlist, node):
        if visited[node]:
            return 
        visited[node] = True
        for key in adjlist[node]:
            self.dfs(visited, adjlist, key)
        
