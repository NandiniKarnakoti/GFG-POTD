# Problem: Graph is Tree or Not
# Difficulty: Medium
# Date: 17 December 2026
# Language: Python

"""
Problem:
Check whether an undirected graph is a tree.
A tree must be connected and contain exactly V-1 edges.
"""

# ---------------------------------------------------
# Approach: Edge Count + Iterative DFS
# Time Complexity: O(V + E)
# Space Complexity: O(V + E)
# ---------------------------------------------------

class Solution:
    def isTree(self, V: int, edges: list[list[int]]) -> bool:
        # code here
        if len(edges)!=V-1:
            return False
        adj=[[] for _ in range(V)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visited=set()
        def dfs(node):
            visited.add(node)
            for nei in adj[node]:
                if nei not in visited:
                    dfs(nei)
        dfs(0)
        return len(visited)==V
