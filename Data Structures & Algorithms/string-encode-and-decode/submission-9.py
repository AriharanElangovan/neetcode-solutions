class Solution:

    def encode(self, strs: List[str]) -> str:
        if(len(strs) == 0):
            return "#EMPTY#";
        encoded = "";
        for i in range(len(strs)):
            encodedStr = "";
            for j in range(len(strs[i])):
                encodedStr+=str(ord(strs[i][j]));
                if(j != len(strs[i])-1):
                    encodedStr+=' ';
            encoded+= encodedStr;
            if(i != len(strs)-1):
                encoded+=',';
        
        return encoded;

    def decode(self, s: str) -> List[str]:
        decodedStrs = [];
        if(s == "#EMPTY#"):
            return decodedStrs;
        if(len(s) == 0):
            return [""];
        encodedStrs = s.split(',');
        for i in range(len(encodedStrs)):
            encodedValues = encodedStrs[i].split();
            decodedStr = "";
            for j in range(len(encodedValues)):
                decodedStr+=chr(int(encodedValues[j]));
            decodedStrs.append(decodedStr);
        return decodedStrs;