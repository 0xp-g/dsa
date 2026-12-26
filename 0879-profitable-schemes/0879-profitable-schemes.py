class Solution:
    def profitableSchemes(self, n: int, minProfit: int, group: list[int], profit: list[int]) -> int:
        length = len(group)
        MOD = 10 ** 9 + 7

        dp = [[[0] * (n + 1) for _ in range(minProfit + 1)] for _ in range(length + 1)]

        for rem in range(minProfit + 1):
            for mem in range(n + 1):
                if rem <= 0:
                    dp[length][rem][mem] = 1
                    dp[length][rem][mem] = 1

        for i in range(length + 1):
            for mem in range(n + 1):
                dp[i][0][mem] = 1
                dp[i][0][mem] = 1

        for i in range(length - 1, -1, -1):
            for rem in range(minProfit, -1, -1):
                for mem in range(n + 1):
                    take = 0

                    if mem >= group[i]:
                        take = dp[i+1][max(0, rem-profit[i])][mem-group[i]] % MOD

                    dp[i][rem][mem] = (take + dp[i+1][rem][mem]) % MOD

        return dp[0][minProfit][n]