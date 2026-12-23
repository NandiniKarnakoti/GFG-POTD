# Problem: Total Point Counts from Intervals
# Difficulty: Easy
# Date: 22 December 2026
# Language: Python

"""
Problem:
Apply range updates on n points and return the final count at each point.
"""

# ---------------------------------------------------
# Approach: Difference Array + Prefix Sum
# Time Complexity: O(n + m), where m = len(intervals)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def pointCounts(self, n: int, intervals: list[list[int]]) -> list[int]:
        # code here
        diff=[0]*(n+1)
        for l,r,count in intervals:
            diff[l]+=count
            diff[r+1]-=count
        ans=[0]*n
        curr=0
        for i in range(n):
            curr+=diff[i]
            ans[i]=curr
        return ans
            
