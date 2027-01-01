# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        l = 1
        r = 2 ** 31 - 1
        res = r
        while l <= r:
            mid = (l+r)//2
            if isBadVersion(mid):
                res = mid
                r = mid-1
            else:
                l = mid+1
        return res