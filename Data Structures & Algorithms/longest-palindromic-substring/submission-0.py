class Solution:
    def longestPalindrome(self, s: str) -> str:
        def match_expand(l, r, s):
            n = len(s)
            return_indices = (0, 0)
            W = 0
            
            while l >= 0 and r < n and s[l] == s[r]:
                return_indices = l, r
                W = r - l + 1
                l, r = l - 1 , r + 1
            
            return return_indices, W
        
        n = len(s)
        longest_length = 0
        longest_indices = (0,0)

        if n == 0: return ''

        for i in range(n):
            # odd
            best_indices, best_length = match_expand(i, i, s)
            if best_length > longest_length:
                longest_indices, longest_length = best_indices, best_length
            
            # even
            best_indices, best_length = match_expand(i, i+1, s)
            if best_length > longest_length:
                longest_indices, longest_length = best_indices, best_length
        
        start , end = longest_indices
        return s[start: end+1]
            






        