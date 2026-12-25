class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if(len(s) == 0):
            return 0;

        charDict = {};
        
        left = 0
        right = 0
        maxValue = 0;
        maxLength = 0;
        for i in range(len(s)):
            right = i;
            charDict[s[i]] = charDict.get(s[i],0)+1;
            maxValue = max(charDict.values());
            while right - left+1-maxValue > k:
                charDict[s[left]] = charDict.get(s[left],0)-1;
                if charDict[s[left]] == 0:
                    charDict.pop(s[left]);
                left+=1;
            maxLength = max(maxLength, right - left+1)

        return maxLength;
        


            



