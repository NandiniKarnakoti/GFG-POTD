# Problem: Shortest Cycle
# Difficulty: Hard
# Date: 10 December 2026
# Language: Python

"""
Problem:
Find the length of the shortest cycle in an undirected graph.
Return -1 if the graph contains no cycle.
"""

# ---------------------------------------------------
# Approach: BFS from Every Vertex
# Time Complexity: O(V * (V + E))
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def shortCycle(self, adj: list[list[int]]) -> int:
        # code here
        ans=float('inf')
        V=len(adj)
        for src in range(V):
            dist=[-1]*V
            parent=[-1]*V
            q=deque([src])
            dist[src]=0
            while q:
                u=q.popleft()
                for v in adj[u]:
                    if dist[v]==-1:
                        dist[v]=dist[u]+1
                        parent[v]=u
                        q.append(v)
                    elif parent[u]!=v:
                        ans=min(ans,dist[u]+dist[v]+1)
        return ans if ans!=float('inf') else -1

        
