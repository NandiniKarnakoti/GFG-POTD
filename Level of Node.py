# Problem: Level of Node
# Difficulty: Medium
# Date: 15 December 2026
# Language: Python

"""
Problem:
Given an undirected acyclic graph, find the minimum number
of edges required to reach vertex x from vertex 0.
Return -1 if x is unreachable.
"""

# ---------------------------------------------------
# Approach: BFS (Breadth-First Search)
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def nodeLevel(self, adj: list[list[int]], x: int) -> int:
        # code here
        from collections import deque
        V=len(adj)
        q=deque([(0,0)])
        visited=[False]*V
        visited[0]=True
        while q:
            node,level=q.popleft()
            if node==x:
                return level
            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei]=True
                    q.append((nei,level+1))
        return -1
        
