# Problem: Reachable Rooms
# Difficulty: Hard
# Date: 14 December 2026
# Language: Python

"""
Problem:
Find the number of rooms that are reachable from every other room
in a directed graph.
"""

# ---------------------------------------------------
# Approach: Kosaraju's Algorithm + SCC Condensation
# Time Complexity: O(n + m)
# Space Complexity: O(n + m)
# ---------------------------------------------------

class Solution:
    def reachableRooms(self, n: int, gates: list[list[int]]) -> int:
        # code here
        adj=[[] for _ in range(n)]
        rev=[[] for _ in range(n)]
        for u,v in gates:
            u-=1
            v-=1
            adj[u].append(v)
            rev[v].append(u)
        visited=[False]*n
        order=[]
        for i in range(n):
            if not visited[i]:
                stack=[(i,0)]
                visited[i]=True
                while stack:
                    u,j=stack[-1]
                    if j<len(adj[u]):
                        v=adj[u][j]
                        stack[-1]=(u,j+1)
                        if not visited[v]:
                            visited[v]=True
                            stack.append((v,0))
                    else:
                        order.append(u)
                        stack.pop()
        visited=[False]*n
        components=[]
        for u in reversed(order):
            if not visited[u]:
                comp=[]
                stack=[u]
                visited[u]=True
                while stack:
                    u=stack.pop()
                    comp.append(u)
                    for v in rev[u]:
                        if not visited[v]:
                            visited[v]=True
                            stack.append(v)
                components.append(comp)
        component_id=[0]*n
        for i,comp in enumerate(components):
            for u in comp:
                component_id[u]=i
        outdegree=[0]*len(components)
        for u,v in gates:
            u-=1
            v-=1
            if component_id[u]!=component_id[v]:
                outdegree[component_id[u]]+=1
        sinks=[i for i in range(len(components)) if outdegree[i]==0]
        if len(sinks)!=1:
            return 0
        return len(components[sinks[0]])
