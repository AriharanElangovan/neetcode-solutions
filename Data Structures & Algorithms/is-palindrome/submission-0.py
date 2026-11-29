class Solution:
    def isPalindrome(self, s: str) -> bool:
        start = 0;
        sLower = "".join(char.lower() for char in s if char.isalnum());
        end = len(sLower)-1;

        while(start < end and sLower[start] == sLower[end]):
            start+=1;
            end-=1;
        
        if(start < end):
            return False;
        return True;