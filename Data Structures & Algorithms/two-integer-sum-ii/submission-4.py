class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        hashmap = {}
        n = len(numbers)
        for i in range(n):
            if target-numbers[i] in hashmap:
                return [hashmap[target-numbers[i]]+1, i+1]
            hashmap[numbers[i]] = i
        return []
