class Solution:
    def isValid(self, s: str) -> bool:
        ans=[]
        for i in range(len(s)):
            if s[i]=='(' or s[i]=='[' or s[i]=='{':
                ans.append(s[i])
            else:
                if not ans:
                    return False
                top=ans.pop()
                if s[i]==')' and top!='(':
                    return False
                if s[i]==']' and top!='[':
                    return False
                if s[i]=='}' and top!='{':
                    return False
        return len(ans)==0
        