class Solution:
    def reverse(self, arr, start, end):
        while start<end:
            arr[start], arr[end] = arr[end], arr[start]
            start+=1
            end-=1

    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k%=n
        # 1. reverse entire arr
        self.reverse(nums, 0, len(nums)-1)
        
        # 3. reverse 0 to k
        self.reverse(nums, 0, k-1)

        # 2. reverse k+1 to n-1
        self.reverse(nums, k, len(nums)-1)



        