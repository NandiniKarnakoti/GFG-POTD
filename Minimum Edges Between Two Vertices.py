# Problem: Minimum Edges Between Two Vertices
# Difficulty: Easy
# Date: 30 November 2026
# Language: Python

"""
Problem:
Find the minimum number of edges in a path from vertex u to v.
Return -1 if no path exists.
"""

# ---------------------------------------------------
# Approach: Breadth First Search (BFS)
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def minEdges(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        from collections import deque
        n=len(adj)
        dist=[-1]*n
        q=deque([u])
        dist[u]=0
        while q:
            node=q.popleft()
            if node==v:
                return dist[node]
            for nei in adj[node]:
                if dist[nei]==-1:
                    dist[nei]=dist[node]+1
                    q.append(nei)
        return -1
