# Problem: Minimum Deques to Sort Array
# Difficulty: Medium
# Date: 26 December 2026
# Language: Python

"""
Problem:
Find the minimum number of deques needed to arrange
the elements in increasing order using front or back insertions.
"""

# ---------------------------------------------------
# Approach: Coordinate Compression + Fenwick Tree + Greedy
# Time Complexity: O(n log n)
# Space Complexity: O(n)
# ---------------------------------------------------

class Solution:
    def minDeques(self, arr: list[int]) -> int:
        # code here
        n=len(arr)
        vals=sorted(arr)
        rank={v:i+1 for i,v in enumerate(vals)}
        bit=[0]*(n+1)
        def add(i):
            while i<=n:
                bit[i]+=1
                i+=i&-i
        def query(i):
            s=0
            while i:
                s+=bit[i]
                i-=i&-i
            return s
        def kth(k):
            idx=0
            step=1<<(n.bit_length()-1)
            while step:
                nxt=idx+step
                if nxt<=n and bit[nxt]<k:
                    idx=nxt
                    k-=bit[nxt]
                step>>=1
            return idx+1
        events=[n+1]*(n+1)
        for v in arr:
            x=rank[v]
            c=query(x-1)
            total=query(n)
            if c and c<total:
                p=kth(c)
                q=kth(c+1)
                events[p]=min(events[p],q)
            add(x)
        suffix=[n+1]*(n+2)
        for i in range(n,0,-1):
            suffix[i]=min(suffix[i+1],events[i])
        ans=0
        i=1
        while i<=n:
            ans+=1
            i=suffix[i]
        return ans
