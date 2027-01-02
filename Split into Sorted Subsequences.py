# Problem: Split into Sorted Subsequences
# Difficulty: Medium
# Date: 2 January 2027
# Language: Python

"""
Problem:
Partition the array into the minimum number of subsequences
such that every subsequence is strictly decreasing.
"""

# ---------------------------------------------------
# Approach: Longest Non-Decreasing Subsequence (LNDS)
# Time Complexity: O(n log n)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def minDecreasingSub(self, arr):
        # code here
        from bisect import bisect_right
        temp=[]
        for x in arr:
            i=bisect_right(temp,x)
            if i==len(temp):
                temp.append(x)
            else:
                temp[i]=x
        return len(temp)
