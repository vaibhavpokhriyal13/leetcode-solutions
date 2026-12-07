class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        currS=0
        maxS=float('-inf')
        for i in nums:
            currS+=i
            if currS>maxS:
                maxS=currS
            if currS<0:
                currS=0
        return maxS
        