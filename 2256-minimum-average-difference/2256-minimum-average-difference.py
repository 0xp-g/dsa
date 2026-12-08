class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        pfx = [0]
        for x in nums:
            pfx.append(pfx[-1]+x)
        fi, si = 1, n-1
        res = inf
        ans = 0
        flag = False
        for i in range(n):
            f = floor((pfx[i+1])/(i+1))
            if n-i-1 == 0:
                flag = True
            if not flag: s = floor((pfx[n]-pfx[i+1])/(n-i-1))
            if flag: s=0
            
            if abs(f - s) < res:
                ans = i
                res=abs(f-s)
        return ans