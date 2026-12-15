class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maxS=0
        n=len(accounts)
        for row in accounts:
            total=sum(row)
            maxS=max(total,maxS)
        return maxS
        