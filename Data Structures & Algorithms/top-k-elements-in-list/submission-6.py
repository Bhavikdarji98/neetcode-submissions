import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_c = {}
        for n in nums:
            freq_c[n] = freq_c.get(n, 0) + 1
        
        res = []
        for n, c in freq_c.items():
            heapq.heappush(res, (c,n))

            if len(res)>k:
                heapq.heappop(res)
        
        return [n[1] for n in res]
