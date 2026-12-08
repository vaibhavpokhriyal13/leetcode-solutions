class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        prefix_Sum=0
        prefix_Sum_Count={0:1}
        for num in nums:
            prefix_Sum+=num
            if (prefix_Sum-k) in prefix_Sum_Count:
                count+=prefix_Sum_Count[prefix_Sum-k]
            if prefix_Sum in prefix_Sum_Count:
                prefix_Sum_Count[prefix_Sum]+=1
            else:
                prefix_Sum_Count[prefix_Sum]=1
        return count

        