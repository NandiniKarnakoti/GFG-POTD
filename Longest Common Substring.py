# Problem: Longest Common Substring
# Difficulty: Medium
# Date: 20 December 2026
# Language: Python

"""
Problem:
Find the length of the longest substring common to both
given strings s1 and s2.
Substring characters must be contiguous and comparison
is case-sensitive.
"""

# ---------------------------------------------------
# Approach: Space Optimized Dynamic Programming
# Time Complexity: O(n * m)
# Space Complexity: O(m)
# ---------------------------------------------------

class Solution:
    def longCommSubstr(self, s1: str, s2: str) -> int:
        # code here
        n,m=len(s1),len(s2)
        dp=[0]*(m+1)
        ans=0
        for i in range(1,n+1):
            for j in range(m,0,-1):
                if s1[i-1]==s2[j-1]:
                    dp[j]=dp[j-1]+1
                    ans=max(ans,dp[j])
                else:
                    dp[j]=0
        return ans
