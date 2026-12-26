class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        length = len(strs)
        zeroes = [0] * length
        ones = [0] * length

        for i, s in enumerate(strs):
            cnt = Counter(s)
            if '1' in cnt:
                ones[i] = cnt['1']
            if '0' in cnt:
                zeroes[i] = cnt['0']

        @cache
        def dp(i, rem0, rem1):
            if i == length:
                return 0
            
            if rem0 <= 0 and rem1 <= 0:
                return 0

            take = 0

            if rem0 >= zeroes[i] and rem1 >= ones[i]:
                take = 1+dp(i+1, rem0-zeroes[i],rem1-ones[i])
            
            return max(take, dp(i+1, rem0, rem1))
        
        return dp(0, m, n)