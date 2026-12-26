class Solution:
    def isPalindrome(self, s: str) -> bool:

        # Remove all non-alphanumeric characters and convert to lowercase
        s = ''.join(c.lower() for c in s if c.isalnum())

        l =0
        r=len(s) -1
        while (l < r):
            
        
            
            
            if s[l] !=s[r]:
                return False
            else:
                l+=1
                r-=1
        return True
            

        
        