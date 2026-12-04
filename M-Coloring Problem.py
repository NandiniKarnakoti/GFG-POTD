# Problem: M-Coloring Problem
# Difficulty: Medium
# Date: 3 December 2026
# Language: Python

"""
Problem:
Check whether an undirected graph can be colored using
at most m colors such that no adjacent vertices share
the same color.
"""

# ---------------------------------------------------
# Approach: Backtracking + Graph Coloring
# Time Complexity: O(m^V * (V + E))
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def graphColoring(self, adj, m):
        # code here
        v=len(adj)
        color=[0]*v
        def isSafe(node,c):
            for nei in adj[node]:
                if color[nei]==c:
                    return False
            return True
        def dfs(node):
            if node==v:
                return True
            for c in range(1,m+1):
                if isSafe(node,c):
                    color[node]=c
                    if dfs(node+1):
                        return True
                    color[node]=0
            return False
        return dfs(0)
