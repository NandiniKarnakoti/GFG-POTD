# Problem: Original Array from Prefix Sums
# Difficulty: Easy
# Date: 21 December 2026
# Language: Python

"""
Problem:
Reconstruct the original array from its prefix sums.
"""

# ---------------------------------------------------
# Approach: Difference of Consecutive Prefix Sums
# Time Complexity: O(n)
# Space Complexity: O(n) for the result array
# ---------------------------------------------------

class Solution:
    def decodeArray(self, presum: list[int]) -> list[int]:
        # code here
        n=len(presum)
        res=[presum[0]]
        for i in range(1,n):
            res.append(presum[i]-presum[i-1])
        return res
