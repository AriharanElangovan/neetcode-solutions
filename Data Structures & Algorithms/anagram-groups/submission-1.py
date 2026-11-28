class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mapStrs = {};
        for i,chrs in enumerate(strs):
            map_key = "".join(sorted(chrs));
            if(map_key in mapStrs):
                mapStrs[map_key].append(chrs);
            else:
                mapStrs[map_key] = [chrs];
        result = [];
        for key, value in mapStrs.items():
            result.append(value);
        return result;