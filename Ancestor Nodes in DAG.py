# Problem: Ancestor Nodes in DAG
# Difficulty: Medium
# Date: 6 December 2026
# Language: Python

"""
Problem:
Find all ancestors of every vertex in a DAG.
Return the ancestors of each vertex in ascending order.
"""

# ---------------------------------------------------
# Approach: DFS from Every Vertex + Sets
# Time Complexity: O(V * (V + E) + V^2 log V)
# Space Complexity: O(V^2)
# ---------------------------------------------------

class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        # Code here
        V=len(adj)
        ans=[set() for _ in range(V)]
        def dfs(u,src):
            for v in adj[u]:
                if src not in ans[v]:
                    ans[v].add(src)
                    dfs(v,src)
        for i in range(V):
            dfs(i,i)
        return [sorted(x) for x in ans]
