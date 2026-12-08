class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count=0
        prefixS=0
        prefixSC={0:1}
        for num in nums:
            prefixS+=num
            if(prefixS-k) in prefixSC:
                count+=prefixSC[prefixS-k]
            if prefixS in prefixSC:
                prefixSC[prefixS]+=1
            else:
                prefixSC[prefixS]=1
        return count
        