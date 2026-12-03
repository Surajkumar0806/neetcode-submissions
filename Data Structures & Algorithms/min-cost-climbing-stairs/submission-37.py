class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        visit = {}
        n = len(cost)
        def way(n):
            if n < 0:
                return 0 
            #bcz way(n-1/n-2) might call n val below 0

            if n <= 1:
                return cost[n]

            if n in visit:
                return visit[n]

            visit[n] = cost[n] + min(way(n-1), way(n-2))

            return visit[n]

        return min(way(n-1), way(n-2))
