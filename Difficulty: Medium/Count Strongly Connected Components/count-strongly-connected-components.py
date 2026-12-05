class Solution:
    def countSCC(self, adj):
        # code here
        V = len(adj)

        # Step 1: Topological sort by finish time (DFS)
        def dfs1(node, visited, stack):
            visited[node] = True
            for neighbor in adj[node]:
                if not visited[neighbor]:
                    dfs1(neighbor, visited, stack)
            stack.append(node)

        # Step 2: Transpose the graph
        def get_transpose():
            transpose = [[] for _ in range(V)]
            for u in range(V):
                for v in adj[u]:
                    transpose[v].append(u)
            return transpose

        # Step 3: DFS on transposed graph
        def dfs2(node, visited, transpose):
            visited[node] = True
            for neighbor in transpose[node]:
                if not visited[neighbor]:
                    dfs2(neighbor, visited, transpose)

        visited = [False] * V
        stack = []

        # First DFS to fill the stack
        for i in range(V):
            if not visited[i]:
                dfs1(i, visited, stack)

        # Get the transposed graph
        transpose = get_transpose()

        # Second DFS based on finishing times
        visited = [False] * V
        scc_count = 0

        while stack:
            node = stack.pop()
            if not visited[node]:
                dfs2(node, visited, transpose)
                scc_count += 1

        return scc_count