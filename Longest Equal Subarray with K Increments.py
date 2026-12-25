# Problem: Longest Equal Subarray with K Increments
# Difficulty: Medium
# Date: 24 December 2026
# Language: Python

"""
Problem:
Find the longest contiguous subarray that can be made equal
using at most k increments.
"""

# ---------------------------------------------------
# Approach: Sliding Window + Monotonic Deque
# Time Complexity: O(n)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def longestEqualK(self, arr: list[int], k: int) -> int:
        # code here
        from collections import deque
        q=deque()
        left=0
        total=0
        ans=0
        for right in range(len(arr)):
            total+=arr[right]
            while q and arr[q[-1]]<=arr[right]:
                q.pop()
            q.append(right)
            while arr[q[0]]*(right-left+1)-total>k:
                total-=arr[left]
                left+=1
                if q[0]<left:
                    q.popleft()
            ans=max(ans,right-left+1)
        return ans
