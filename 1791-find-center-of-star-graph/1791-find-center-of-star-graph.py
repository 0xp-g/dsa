class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        s = set(edges[0])
        for x in edges:
            s = s.intersection(set(x))
        return s.pop()