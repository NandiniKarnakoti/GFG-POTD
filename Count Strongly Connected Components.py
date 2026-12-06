# Problem: Count Strongly Connected Components
# Difficulty: Medium
# Date: 5 December 2026
# Language: Python

"""
Problem:
Find the number of strongly connected components in a directed graph.
"""

# ---------------------------------------------------
# Approach: Kosaraju's Algorithm (Two DFS Traversals)
# Time Complexity: O(V + E)
# Space Complexity: O(V + E)
# ---------------------------------------------------

class Solution:
    def countSCC(self, adj):
        # code here
        n=len(adj)
        vis=[False]*n
        st=[]
        def dfs(u):
            vis[u]=True
            for v in adj[u]:
                if not vis[v]:
                    dfs(v)
            st.append(u)
        for i in range(n):
            if not vis[i]:
                dfs(i)
        rev=[[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                rev[v].append(u)
        vis=[False]*n
        def dfs2(u):
            vis[u]=True
            for v in rev[u]:
                if not vis[v]:
                    dfs2(v)
        ans=0
        while st:
            u=st.pop()
            if not vis[u]:
                dfs2(u)
                ans+=1
        return ans
