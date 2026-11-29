class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = {};
        for num in nums:
            counter[num] = counter.get(num,0)+1;
        
        buckets = [[] for _ in range(len(nums)+1)];

        for key,value in counter.items():
            buckets[value].append(key);

        result = [];

        for i in range(len(buckets)-1,0,-1):
            for num in buckets[i]:
                if(len(result) < k):
                    result.append(num);
                else:
                    break;
        return result;