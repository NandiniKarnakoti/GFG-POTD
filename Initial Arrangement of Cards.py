# Problem: Initial Arrangement of Cards
# Difficulty: Medium
# Date: 31 December 2026
# Language: Python

"""
Problem:
Find the initial arrangement of n cards such that
the removal process produces cards in increasing order.
"""

# ---------------------------------------------------
# Approach: Deque + Reverse Simulation
# Time Complexity: O(n)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def rotation(self, n: int) -> list[int]:
        # code here
        from collections import deque
        q=deque()
        for i in range(n,0,-1):
            q.appendleft(i)
            q.rotate(i)
        return list(q)
