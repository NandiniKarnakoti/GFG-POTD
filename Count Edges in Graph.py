# Problem: Count Edges in Graph
# Difficulty: Easy
# Date: 27 November 2026
# Language: Python

"""
Problem:
Given an undirected graph represented by an adjacency list,
return the total number of edges.
"""

# ---------------------------------------------------
# Approach: Adjacency List + Handshaking Lemma
# Time Complexity: O(V + E)
# Space Complexity: O(1)
# ---------------------------------------------------

class Solution:
    def countEdges(self, adj: list[list[int]]) -> int:
        # code here
        cnt=0
        for i in adj:
            cnt+=len(i)
        return cnt//2
            
