class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        tracker = {};

        for i,s in enumerate(strs):
            scopy = "".join(sorted(s));

            if scopy not in tracker:
                tracker[scopy] = [];
                tracker[scopy].append(s);
            else:
                tracker[scopy].append(s);

        ans = [];
        for key, values in tracker.items():
            ans.append(values);
        return ans;        
