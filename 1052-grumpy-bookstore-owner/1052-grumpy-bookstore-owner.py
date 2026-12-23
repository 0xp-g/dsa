class Solution:
    def maxSatisfied(self, customers: list[int], grumpy: list[int], minutes: int) -> int:
        n = len(grumpy)
        res = 0
        ans = 0
        l = 0

        for i in range(n):
            if grumpy[i] == 0:
                res += customers[i]

        for r in range(n):
            while l <= r and r - l + 1 > minutes:
                if grumpy[l] == 1:
                    res -= customers[l]
                l += 1
            if grumpy[r] == 1:
                res += customers[r]
            
            ans = max(ans, res)
        return ans