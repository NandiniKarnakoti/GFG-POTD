# Problem: Sum of Subarray Ranges
# Difficulty: Medium
# Date: 28 December 2026
# Language: Python

"""
Problem:
Find the sum of (maximum - minimum) over all non-empty subarrays.
"""

# ---------------------------------------------------
# Approach: Monotonic Stack + Contribution Technique
# Time Complexity: O(n)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def subarrayRanges(self, arr: list[int]) -> int:
        # code here
        n=len(arr)
        def calc(largest):
            stack=[]
            total=0
            for i in range(n+1):
                while stack and (i==n or (arr[stack[-1]]<arr[i] if largest else arr[stack[-1]]>arr[i])):
                    j=stack.pop()
                    k=stack[-1] if stack else -1
                    total+=arr[j]*(j-k)*(i-j)
                stack.append(i)
            return total
        return calc(True)-calc(False)
            
