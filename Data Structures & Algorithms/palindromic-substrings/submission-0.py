class Solution:
    def countSubstrings(self, s: str) -> int:
        if len(s) == 1: return 1
        count = 0
        
        def match_expand(l, r, s):
            n = len(s)
            while l >= 0 and r < n and s[l]==s[r]:
                nonlocal count 
                count += 1
                l, r = l-1, r+1
            
        for i in range(len(s)):
            match_expand(i,i,s)
            match_expand(i,i+1,s)
        
        return count

        