# Problem: Minimum Spanning Tree (Prim's Algorithm)
# Difficulty: Medium
# Date: 8 December 2026
# Language: Python

"""
Problem:
Find the sum of weights of all edges in the Minimum Spanning Tree
of a connected, weighted, undirected graph.
"""

# ---------------------------------------------------
# Approach: Prim's Algorithm using Min-Heap
# Time Complexity: O(E log E)
# Space Complexity: O(V + E)
# ---------------------------------------------------

class Solution:
    def primMST(self, adj: list[list[list[int]]]) -> int:
        # code here
        import heapq
        V=len(adj)
        vis=[False]*V
        pq=[(0,0)]
        total=0
        while pq:
            wt,u=heapq.heappop(pq)
            if vis[u]:
                continue
            vis[u]=True
            total+=wt
            for v,w in adj[u]:
                if not vis[v]:
                    heapq.heappush(pq,(w,v))
        return total
        
