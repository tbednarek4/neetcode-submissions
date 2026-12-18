from math import ceil
from heapq import heapify_max

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        heapify_max(piles)
        min_k, max_k = 1, piles[0]
        while min_k <= max_k:
            time = 0
            mid_k = (min_k + max_k) // 2
            for num in piles:
                time += ceil(num / mid_k)
            if time > h:
                min_k = mid_k + 1
            else:
                max_k = mid_k - 1

        return min_k