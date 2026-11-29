class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(text)}#{text}" for text in strs);

    def decode(self, s: str) -> List[str]:
        result = [];
        i = 0;

        while(i < len(s)):
            separator = s.find('#',i);
            strLen = int(s[i:separator]);

            result.append(s[separator+1: separator+strLen+1]);
            i = separator+strLen+1;
        return result;