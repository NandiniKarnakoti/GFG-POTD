# Problem: Path Exists Between Two Vertices
# Difficulty: Easy
# Date: 28 November 2026
# Language: Python

"""
Problem:
Given an undirected graph and two vertices u and v,
check whether a path exists between them.
"""

# ---------------------------------------------------
# Approach: Depth First Search (DFS)
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def checkPath(self, adj: list[list[int]], u: int, v: int) -> bool:
        # code here
        visited=[False]*len(adj)
        def dfs(node):
            if node==v:
                return True
            visited[node]=True
            for nei in adj[node]:
                if not visited[nei]:
                    if dfs(nei):
                        return True
            return False
        return dfs(u)
