import heapq
from collections import Counter
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Count frequencies
        freq_c = Counter(nums)
        
        res = []
        for n, c in freq_c.items():
            # Push (frequency, number) to sort by frequency
            heapq.heappush(res, (c, n))

            # Maintain heap size of k
            if len(res) > k:
                heapq.heappop(res)
        
        # Extract the number from the (frequency, number) tuple
        return [item[1] for item in res]
