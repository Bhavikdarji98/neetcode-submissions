class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        map = {}
        for n in nums:
            map[n] = map.get(n, 0)+1
        
        nums[:len(map)] = map.keys()
        return len(map)