# Problem: Undirected Graph Cycle
# Difficulty: Medium
# Date: 1 December 2026
# Language: Python

"""
Problem:
Check whether an undirected graph contains a cycle.
The graph may have multiple connected components.
"""

# ---------------------------------------------------
# Approach: DFS + Parent Tracking
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
	def isCycle(self, adj: list) -> bool:
		# Code here
		V=len(adj)
        visited=[False]*V
        def dfs(node,parent):
            visited[node]=True
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    if dfs(neighbor,node):
                        return True
                elif neighbor!=parent:
                    return True
            return False
        for i in range(V):
            if not visited[i]:
                if dfs(i,-1):
                    return True
        return False
