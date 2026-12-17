class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        left=0
        seen=set()
        maxlen=0
        for i in range(n):
            while s[i] in seen:
                seen.remove(s[left])
                left+=1
            if (s[i] not in seen):
                seen.add(s[i])
                maxlen=max(maxlen,i-left+1)
        return maxlen
        