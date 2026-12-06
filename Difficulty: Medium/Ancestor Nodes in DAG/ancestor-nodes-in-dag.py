class Solution:
    def findAncestors(self, adj: list[list[int]]) -> list[list[int]]:
        # Code here
        n=len(adj)
        fin=[]
        trans=[[] for _ in range(n)]
        for u in range(n):
            for v in adj[u]:
                trans[v].append(u)
        def dfs(trans,u,visited,result):
            visited[u]=True
            result.add(u)
            for neigh in trans[u]:
                if visited[neigh]==False:
                    dfs(trans,neigh,visited,result)
        for u in range(n):
            visited=[False]*n
            result=set()
            for v in trans[u]:
                dfs(trans,v,visited,result)
            fin.append(sorted(list(result)))    
        return fin    