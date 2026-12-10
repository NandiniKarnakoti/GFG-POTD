# Problem: Minimum Weight Cycle
# Difficulty: Hard
# Date: 10 December 2026
# Language: Python

"""
Problem:
Find the minimum total weight of a cycle in an undirected,
weighted graph. The graph is guaranteed to contain a cycle.
"""

# ---------------------------------------------------
# Approach: Dijkstra's Algorithm + Edge Removal
# Time Complexity: O(E * (V + E) * log V)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def findMinCycle(self, adj: list[list[list[int]]]) -> int:
        # code here
        import heapq
        ans=float('inf')
        V=len(adj)
        for u in range(V):
            for v,w in adj[u]:
                if u<v:
                    dist=[float('inf')]*V
                    dist[u]=0
                    pq=[(0,u)]
                    while pq:
                        d,node=heapq.heappop(pq)
                        if d>dist[node]:
                            continue
                        for nei,wt in adj[node]:
                            if (node==u and nei==v and wt==w) or (node==v and nei==u and wt==w):
                                continue
                            if dist[nei]>d+wt:
                                dist[nei]=d+wt
                                heapq.heappush(pq,(dist[nei],nei))
                    if dist[v]!=float('inf'):
                        ans=min(ans,dist[v]+w)
        return ans
        
