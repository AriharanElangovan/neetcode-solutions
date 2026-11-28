class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = [];
        tracker = {};
        for num in nums:
            if num not in tracker:
                tracker[num] = 1;
            else:
                tracker[num] += 1;

        sortedValues = sorted(tracker.values());
        sortedValues = sortedValues[len(sortedValues)-k:];
        for key, val in tracker.items():
            if(val in sortedValues and key not in ans):
                ans.append(key);
        return ans;
