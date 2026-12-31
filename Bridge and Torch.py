# Problem: Bridge and Torch
# Difficulty: Medium
# Date: 30 December 2026
# Language: Python

"""
Problem:
Find the minimum total time required for all people
to cross a bridge using one torch and a maximum of
two people per crossing.
"""

# ---------------------------------------------------
# Approach: Sorting + Greedy
# Time Complexity: O(n log n)
# Space Complexity: O(1) auxiliary space (excluding sorting)
# ---------------------------------------------------

class Solution:
    def minTime(self, times: list[int]) -> int:
        # code here
        times.sort()
        n=len(times)
        ans=0
        while n>3:
            option1=times[0]+2*times[1]+times[n-1]
            option2=2*times[0]+times[n-2]+times[n-1]
            ans+=min(option1,option2)
            n-=2
        if n==3:
            ans+=times[0]+times[1]+times[2]
        elif n==2:
            ans+=times[1]
        elif n==1:
            ans+=times[0]
        return ans
