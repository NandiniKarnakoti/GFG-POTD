# Problem: Minimum Subsets with Distinct
# Difficulty: Easy
# Date: 29 December 2026
# Language: Python

"""
Problem:
Divide an array into the minimum number of subsets
such that every subset contains distinct elements.
"""

# ---------------------------------------------------
# Approach: Frequency Counting
# Time Complexity: O(n)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def minSubsets(self, arr: list[int]) -> int:
        # code here
        freq={}
        for ch in arr:
            freq[ch]=freq.get(ch,0)+1
        return max(freq.values())
