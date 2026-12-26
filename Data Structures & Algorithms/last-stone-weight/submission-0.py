import heapq
from typing import List

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]  # Convert to negative for max-heap behavior
        heapq.heapify(stones)

        while len(stones) > 1:
            first = -heapq.heappop(stones)  # Get largest
            second = -heapq.heappop(stones)  # Get second largest

            if first > second:  # Push back the difference (negated)
                heapq.heappush(stones, -(first - second))

        return -stones[0] if stones else 0  # Return last stone's weight or 0
