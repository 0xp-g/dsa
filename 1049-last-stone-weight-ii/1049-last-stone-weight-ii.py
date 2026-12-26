class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        total = sum(stones)
        n = len(stones)
        
        @lru_cache(None)
        def dp(i, sum1):
            if i == n:
                return abs(sum1 - (total - sum1))
            
            take_s1 = dp(i+1, sum1+stones[i]) #nottakes2
            take_s2 = dp(i+1, sum1) #nottakes1

            return min(take_s1, take_s2)
        
        return dp(0, 0)