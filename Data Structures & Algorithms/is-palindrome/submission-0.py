class Solution:
    def isAlphanumeric(self, c: str) -> bool:
        if( (c <= 'Z' and c >= 'A') or (c <= 'z' and c >= 'a') or (c <= '9' and c >= '0')):
            return True

        return False

    def isPalindrome(self, s: str) -> bool:
        if len(s) == 1:
            return True
        
        l = 0
        r = len(s)-1
        while l<r:

            if not self.isAlphanumeric(s[l]):
                l+=1
                continue
            
            if not self.isAlphanumeric(s[r]):
                r-=1
                continue

            if s[l].lower() != s[r].lower():
                return False
            
            l+=1
            r-=1
        
        return True