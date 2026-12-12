# Problem: Graph Diameter
# Difficulty: Medium
# Date: 12 December 2026
# Language: Python

"""
Problem:
Find the diameter of an undirected connected tree.
The diameter is the number of edges in the longest path
between any two vertices.
"""

# ---------------------------------------------------
# Approach: Two DFS Traversals
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def diameter(self, adj: list) -> int:
        # Code here
        def dfs(node,parent,dist):
            farthest=(dist,node)
            for nei in adj[node]:
                if nei!=parent:
                    result=dfs(nei,node,dist+1)
                    if result[0]>farthest[0]:
                        farthest=result
            return farthest
        farthest=dfs(0,-1,0)
        return dfs(farthest[1],-1,0)[0]
