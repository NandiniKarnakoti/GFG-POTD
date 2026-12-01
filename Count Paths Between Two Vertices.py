# Problem: Count Paths Between Two Vertices
# Difficulty: Medium
# Date: 30 November 2026
# Language: Python

"""
Problem:
Count the number of distinct directed paths from vertex u to v
in a DAG. Return the result modulo 10^9 + 7.
"""

# ---------------------------------------------------
# Approach: DFS + Memoization
# Time Complexity: O(V + E)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def countPaths(self, adj: list[list[int]], u: int, v: int) -> int:
        # code here
        MOD=10**9+7
        dp=[-1]*len(adj)
        def dfs(node):
            if node==v:
                return 1
            if dp[node]!=-1:
                return dp[node]
            dp[node]=0
            for nei in adj[node]:
                dp[node]=(dp[node]+dfs(nei))%MOD
            return dp[node]
        return dfs(u)
