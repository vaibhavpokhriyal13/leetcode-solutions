class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        n=len(nums)
        Sum=0
        for i in range(n):
            nums[i]+=Sum
            Sum=nums[i]
        return nums
        