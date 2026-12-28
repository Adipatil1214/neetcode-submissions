class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        n=len(s)


        if len(s) != len(t):
            return False
        
        while n>0:
            found = t.find(s[n-1])
            t = t[:found] + t[found+1:]
            n-=1
        if len(t)==0:
            return True
        return False
