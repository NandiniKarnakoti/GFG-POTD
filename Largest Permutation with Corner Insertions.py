# Problem: Largest Permutation with Corner Insertions
# Difficulty: Easy
# Date: 23 December 2026
# Language: Python

"""
Problem:
Construct the lexicographically largest array by processing
elements from left to right and inserting each at either end.
"""

# ---------------------------------------------------
# Approach: Greedy + Doubly Linked List
# Time Complexity: O(n)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def largestPermutation(self, arr: list[int]) -> list[int]:
        # code here
        from collections import deque
        res=deque()
        run=0
        for x in arr:
            if not res:
                res.append(x)
                run=1
            elif x>res[0]:
                res.appendleft(x)
                run=1
            elif x<res[0]:
                res.append(x)
            elif run==len(res):
                res.appendleft(x)
                run+=1
            elif x>res[run]:
                res.appendleft(x)
                run+=1
            else:
                res.append(x)
        return list(res)
