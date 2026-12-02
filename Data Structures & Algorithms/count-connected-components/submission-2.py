class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visit = set()
        count = 0
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        def dfs(node):
            if node in visit:
                return 
            visit.add(node)
            for nei in graph[node]:
                if nei not in visit:
                    dfs(nei)

        for node in range(n):
            if node not in visit:
                count+=1
                dfs(node)
        return count