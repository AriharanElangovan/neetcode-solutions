class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False;
        strmap = {};
        for ch in s:
            strmap[ch] = strmap.get(ch, 0) + 1;
        
        for ch in t:
            if(ch not in strmap):
                return False;
            else:
                strmap[ch]-=1;
            if(strmap[ch] < 0):
                return False;

        return True if all(v == 0 for v in strmap.values()) else False;
        