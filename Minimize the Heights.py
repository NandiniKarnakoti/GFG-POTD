# Problem: Minimize the Heights
# Difficulty: Medium
# Date: 19 December 2026
# Language: Python

"""
Problem:
For every tower, either increase or decrease its height by k
exactly once. Find the minimum possible difference between
the maximum and minimum modified heights.
No height can become negative.
"""

# ---------------------------------------------------
# Approach: Sorting + Greedy
# Time Complexity: O(n log n)
# Space Complexity: O(1) auxiliary (excluding sorting)
# ---------------------------------------------------

class Solution:
    def getMinDiff(self, arr: list[int], k: int) -> int:
        # code here
        n=len(arr)
        if n==1:
            return 0
        arr.sort()
        ans=arr[-1]-arr[0]
        for i in range(1,n):
            if arr[i]-k<0:
                continue
            mini=min(arr[0]+k,arr[i]-k)
            maxi=max(arr[-1]-k,arr[i-1]+k)
            ans=min(ans,maxi-mini)
        return ans
