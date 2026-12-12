class Solution:
    def climbStairs(self, n: int) -> int:
        cache = {}

        def dfs(i):
            if i > n:
                return 0
            
            if i == n:
                return 1
            
            if ((i+1) in cache):
                step1 = cache[i+1]
            else:
                step1 = cache[i+1] = dfs(i+1)

            if (i+2 in cache):
                step2 = cache[i+2]
            else:
                step2 = cache[i+2] = dfs(i+2)
            
            return step1 + step2
        
        return dfs(0)
            
            