class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        
        def helper(s1:str,s2:str,i:int,j:int):
            if len(s1)<=i:
                return True
            if len(s2)<=j:
                return False
            if len(s1)-1==i and len(s2)-1==j:
                return True
            if s1[i]==s2[j]:
                return helper(s1,s2,i+1,j+1)
            else:
                return helper(s1,s2,i,j+1)
        return helper(s,t,0,0)