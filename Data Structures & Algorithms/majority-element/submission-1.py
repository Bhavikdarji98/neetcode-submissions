class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        hashmap = {}
        for n in nums:
            hashmap[n]=hashmap.get(n, 0) + 1
        N = len(nums)
        for n, freq in hashmap.items():
            if freq>N/2:
                return n
    