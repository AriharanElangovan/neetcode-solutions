class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False;
        strmap = {};
        for i in range(len(s)):
            if(s[i] in strmap):
                strmap[s[i]] += 1;
            else:
                strmap[s[i]] = 1;
        
        for i in range(len(t)):
            if(t[i] not in strmap):
                return False;
            else:
                strmap[t[i]]-=1;

        for key, value in strmap.items():
            if value != 0:
                return False;
        return True;
        