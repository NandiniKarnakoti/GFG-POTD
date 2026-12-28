# Problem: Lexicographically Largest Bitonic Sequence
# Difficulty: Easy
# Date: 27 December 2026
# Language: Python

"""
Problem:
Construct the lexicographically largest bitonic sequence
of length n using values within [l, r].
Both increasing and decreasing parts must be strictly monotonic.
"""

# ---------------------------------------------------
# Approach: Greedy Construction
# Time Complexity: O(n)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def bitonicArray(self, n: int, l: int, r: int) -> list[int]:
        # code here
        k=max(2,n-(r-l+1)+1)
        if k>n-1 or k>r-l+1:
            return [-1]
        ans=list(range(r-k+1,r+1))
        for i in range(1,n-k+1):
            ans.append(r-i)
        return ans
            
