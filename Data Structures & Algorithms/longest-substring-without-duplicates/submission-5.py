class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if(len(s) == 0):
            return 0;
        result = s[0];
        maxSubstr = s[0];
        i = 1;
        while(i < len(s)):
            if(maxSubstr.find(s[i]) == -1):
                maxSubstr+=s[i]
            else:
                maxSubstr = maxSubstr[maxSubstr.index(s[i])+1:];
                maxSubstr += s[i];
            i+=1;
            if(len(maxSubstr) > len(result)):
                result = maxSubstr;
        return len(result);

        