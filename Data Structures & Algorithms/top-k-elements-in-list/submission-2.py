class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = [];
        tracker = {};
        for num in nums:
            if num not in tracker:
                tracker[num] = 1;
            else:
                tracker[num] += 1;

        freq = [[] for i in range(len(nums)+1)]

        for key, val in tracker.items():
            freq[val].append(key);

        for i in range(len(freq)-1,0,-1):
            for j in range(len(freq[i])):
                ans.append(freq[i][j]);
                if(len(ans) == k):
                    return ans;
