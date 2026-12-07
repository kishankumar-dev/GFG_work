class Solution:
    def findCheapestCost(self, V: int, edges: list[list[int]], src: int, dst: int, k: int) -> int:
        # code here

        dist = [float('inf')] * V
        dist[src] = 0

        # At most k intermediate nodes means k + 1 edges
        for i in range(k + 1):

            temp = dist.copy()

            for edge in edges:

                u, v, w = edge

                if dist[u] != float('inf'):
                    temp[v] = min(
                        temp[v],
                        dist[u] + w
                    )

            dist = temp

        return -1 if dist[dst] == float('inf') else dist[dst]