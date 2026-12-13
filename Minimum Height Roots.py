# Problem: Minimum Height Roots
# Difficulty: Medium
# Date: 13 December 2026
# Language: Python

"""
Problem:
Find all vertices that produce the minimum possible tree height
when chosen as the root.
"""

# ---------------------------------------------------
# Approach: Leaf Trimming using BFS
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def minHeightRoot(self, adj: list[list[int]]) -> list[int]:
        # Code here
        from collections import deque
        n=len(adj)
        if n<=2:
            return list(range(n))
        degree=[len(x) for x in adj]
        q=deque(i for i in range(n) if degree[i]==1)
        remaining=n
        while remaining>2:
            size=len(q)
            remaining-=size
            for _ in range(size):
                u=q.popleft()
                for v in adj[u]:
                    degree[v]-=1
                    if degree[v]==1:
                        q.append(v)
        return list(q)
