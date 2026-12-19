# Problem: Shortest Path from Source to Destination
# Difficulty: Medium
# Date: 18 December 2026
# Language: Python

"""
Problem:
Find the shortest path between src and dest in an undirected
weighted graph. If multiple shortest paths exist, return
the lexicographically smallest one.
Return [-1] if no path exists.
"""

# ---------------------------------------------------
# Approach: Dijkstra + Greedy Path Reconstruction
# Time Complexity: O((V + E) log V)
# Space Complexity: O(V + E)
# ---------------------------------------------------

class Solution:
    def shortestPath(self, adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
        # code here
        import heapq
        def dijkstra(start):
            V=len(adj)
            dist = [float('inf')] * (V + 1)
            dist[start] = 0
            pq = [(0, start)]
            while pq:
                d, u = heapq.heappop(pq)
                if d != dist[u]:
                    continue
                for v, w in adj[u - 1]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        heapq.heappush(pq, (nd, v))
            return dist
        dist1 = dijkstra(src)
        if dist1[dest] == float('inf'):
            return [-1]
        dist2 = dijkstra(dest)
        ans = [src]
        u = src
        while u != dest:
            for v, w in sorted(adj[u - 1]):
                if dist1[u] + w + dist2[v] == dist1[dest]:
                    ans.append(v)
                    u = v
                    break
        return ans
