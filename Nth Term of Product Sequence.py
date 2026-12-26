# Problem: Nth Term of Product Sequence
# Difficulty: Medium
# Date: 25 December 2026
# Language: Python

"""
Problem:
Find the nth term where each new term is the product
of the previous k terms, modulo 10^9 + 7.
"""

# ---------------------------------------------------
# Approach: Sliding Product + Modular Inverse
# Time Complexity: O(n + k log MOD)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def findNthTerm(self, n: int, arr: list[int]) -> int:
        # code here
        MOD=10**9+7
        k=len(arr)
        ans=[x%MOD for x in arr]
        prod=1
        for x in ans:
            prod=(prod*x)%MOD
        for i in range(k,n+1):
            curr=prod
            ans.append(curr)
            prod=(prod*curr)%MOD
            prod=(prod*pow(ans[i-k],MOD-2,MOD))%MOD
        return ans[n]
        
