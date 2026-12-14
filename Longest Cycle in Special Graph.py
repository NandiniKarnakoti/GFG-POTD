# Problem: Longest Cycle in Special Graph
# Difficulty: Hard
# Date: 13 December 2026
# Language: Python

"""
Problem:
Find the length of the longest cycle in a directed graph
where every vertex has at most one outgoing edge.
Return -1 if no cycle exists.
"""

# ---------------------------------------------------
# Approach: DFS Traversal with Global Timestamps
# Time Complexity: O(V)
# Space Complexity: O(V)
# ---------------------------------------------------

class Solution:
    def longestCycle(self, adj: list[list[int]]) -> int:
        # code here
        V=len(adj)
        visited=[-1]*V
        ans=-1
        time=0
        for i in range(V):
            if visited[i]!=-1:
                continue
            node=i
            while node!=-1 and visited[node]==-1:
                visited[node]=time
                time+=1
                node=adj[node][0] if adj[node] else -1
            if node!=-1 and visited[node]>=visited[i]:
                ans=max(ans,time-visited[node])
        return ans
