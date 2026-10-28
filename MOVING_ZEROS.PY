class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        n = len(nums)

        for i in range(n):
            for j in range(n-1-i):
                if nums[j] == 0:
                    nums[j], nums[j + 1] = nums[j + 1], nums[j]

        
    
