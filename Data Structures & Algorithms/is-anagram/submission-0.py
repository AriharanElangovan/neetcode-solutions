class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False;
        scopy = sorted(s);
        tcopy = sorted(t);

        i = 0;
        while(i<len(scopy) and scopy[i] == tcopy[i]):
            i+=1;
        
        if(i != len(s)):
            return False;
        return True;