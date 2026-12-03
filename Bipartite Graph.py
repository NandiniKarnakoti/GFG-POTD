# Problem: Bipartite Graph
# Difficulty: Medium
# Date: 2 December 2026
# Language: Python

"""
Problem:
Check whether an undirected graph can be divided into
two sets such that no two adjacent vertices belong
to the same set.
"""

# ---------------------------------------------------
# Approach: BFS + Two-Coloring
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def isBipartite(self, adj: list[list[int]]) -> bool:
        # code here
        from collections import deque
        n=len(adj)
        color=[-1]*n
        for i in range(n):
            if color[i]==-1:
                q=deque([i])
                color[i]=0
                while q:
                    node=q.popleft()
                    for neighbor in adj[node]:
                        if color[neighbor]==-1:
                            color[neighbor]=1-color[node]
                            q.append(neighbor)
                        elif color[neighbor]==color[node]:
                            return False
        return True
        
