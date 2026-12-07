class Solution:
    def isValid(self, s: str) -> bool:
        braks = {"(":")","[":"]","{":"}"}
        if len(s)<2:
            return False
        stack=[]
        for i in range(len(s)):
            if s[i] in braks.keys():
                stack.append(s[i])
            elif s[i] in braks.values():
                if len(stack) >0 and braks[stack[-1]]==s[i]:
                    stack.pop()
                else: 
                    return False

                
        return not stack
        