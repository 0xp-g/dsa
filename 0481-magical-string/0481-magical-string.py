class Solution:
    def magicalString(self, n: int) -> int:
        if n <= 3:
            return 1
        s = [1, 2, 2]
        last = 2
        curr = 2
        while last < n:
            if s[curr] == 2 and s[last] == 1:
                s.append(2)
                last += 1
                if last >= n-1:
                    break
                s.append(2)
                last += 1
            elif s[curr] == 2 and s[last] == 2:
                s.append(1)
                last += 1
                if last >= n-1:
                    break
                s.append(1)
                last += 1
            elif s[curr] == 1 and s[last] == 1:
                s.append(2)
                last += 1
            elif s[curr] == 1 and s[last] == 2:
                s.append(1)
                last += 1
            curr += 1
            if last >= n-1:
                break
        return s.count(1)