class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hmap = Counter(bulbs)
        return sorted([k for k, v in hmap.items() if v % 2 == 1])