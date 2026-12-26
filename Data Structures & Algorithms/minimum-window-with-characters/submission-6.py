class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if(len(t) > len(s)):
            return "";
        tCounter = {}
        for i in range(len(t)):
            tCounter[t[i]] = tCounter.get(t[i], 0)+1;
        
        sCounter = {}
        finalAnswer = ""
        left = 0;
        right = 0;
        minLength = float("inf") 

        for i in range(len(s)):
            right = i;
            sCounter[s[i]] = sCounter.get(s[i],0)+1

            if right-left+1 >= len(t):
                isValid = True;

                for char,value in tCounter.items():
                    if sCounter.get(char,0) < value:
                        isValid = False;
                        break;
                
                while left<right and sCounter.get(s[left],0) > tCounter.get(s[left],0):
                    sCounter[s[left]] = sCounter.get(s[left],0)-1;
                    left+=1;
                if isValid and right-left+1 < minLength:
                    minLength = right-left+1;
                    finalAnswer = s[left: right+1];
        return finalAnswer;
