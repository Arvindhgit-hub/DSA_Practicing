class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        result = ""
        def palindrome (left , right ):
            
            while left>=0 and right<n:
                if s[left]!=s[right]:
                    break
                left-=1
                right+=1
            
            return s[left+1:right]

        for i in range(n):
            left = i 
            right =i
            odd_palind = palindrome(i,i)
            even_palind = palindrome(i,i+1)
            
            if len(odd_palind)>len(result):
                result = odd_palind
            if len(even_palind)>len(result):
                result = even_palind
        return result
            
        