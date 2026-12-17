# Problem: Euler Circuit and Path
# Difficulty: Medium
# Date: 16 December 2026
# Language: Python

"""
Problem:
Determine whether an undirected graph contains an Eulerian
Circuit, Eulerian Path, or neither.

Return 2 for Eulerian Circuit, 1 for Eulerian Path,
and 0 if neither exists.
"""

# ---------------------------------------------------
# Approach: DFS + Degree Counting
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
	def isEulerCircuit(self, adj):
		# code here
        n=len(adj)
        visited=[False]*n
        start=-1
        for i in range(n):
            if adj[i]:
                start=i
                break
        if start==-1:
            return 2
        stack=[start]
        visited[start]=True
        while stack:
            node=stack.pop()
            for nei in adj[node]:
                if not visited[nei]:
                    visited[nei]=True
                    stack.append(nei)
        for i in range(n):
            if adj[i] and not visited[i]:
                return 0
        odd=0
        for i in range(n):
            if len(adj[i])%2!=0:
                odd+=1
        if odd==0:
            return 2
        elif odd==2:
            return 1
        return 0
