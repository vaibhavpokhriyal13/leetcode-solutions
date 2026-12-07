class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        charS=set()
        left=0
        maxlen=0
        for i in range(n):
            if s[i] not in charS:
                charS.add(s[i])
                maxlen=max(maxlen,i-left+1)
            else:
                while s[i] in charS:
                    charS.remove(s[left])
                    left+=1
                charS.add(s[i])
        return maxlen
        