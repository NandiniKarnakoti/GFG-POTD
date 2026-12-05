# Problem: Directed Graph Cycle
# Difficulty: Medium
# Date: 4 December 2026
# Language: Python

"""
Problem:
Check whether a directed graph contains a cycle.
The graph may have multiple connected components and self-loops.
"""

# ---------------------------------------------------
# Approach: DFS with Recursion Stack
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def isCyclic(self, adj: list[list[int]]) -> bool:
        # code here
        V=len(adj)
        vis = [0] * V
        pathVis = [0] * V
        def dfs(node):
            vis[node] = 1
            pathVis[node] = 1
            for nei in adj[node]:
                if not vis[nei]:
                    if dfs(nei):
                        return True
                elif pathVis[nei]:
                    return True
            pathVis[node] = 0
            return False
        for i in range(V):
            if not vis[i]:
                if dfs(i):
                    return True
        return False
