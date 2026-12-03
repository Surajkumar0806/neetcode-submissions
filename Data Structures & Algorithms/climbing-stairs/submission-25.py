class Solution:
    def climbStairs(self, n: int) -> int:
        #topdown
        visit = {}

        def way(n):
            if n <= 1:
                return 1

            if n in visit:
                return visit[n]

            visit[n] = way(n-1) + way(n-2)
            return visit[n]
        
        return way(n)