# Problem: Shortest Path with at most k Nodes
# Difficulty: Medium
# Date: 7 December 2026
# Language: Python

"""
Problem:
Find the minimum cost path from src to dst using
at most k intermediate nodes in a weighted directed graph.
Return -1 if no valid path exists.
"""

# ---------------------------------------------------
# Approach: Modified Bellman-Ford Algorithm
# Time Complexity: O((k + 1) * E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        # code here
        INF=float('inf')
        dist=[INF]*V
        dist[src]=0
        for _ in range(k+1):
            temp=dist[:]
            for u,v,w in edges:
                if dist[u]!=INF:
                    temp[v]=min(temp[v],dist[u]+w)
            dist=temp
        return dist[dst] if dist[dst]!=INF else -1
