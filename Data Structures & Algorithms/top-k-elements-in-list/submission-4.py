class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashMap = {};
        for num in nums:
            if num in hashMap:
                hashMap[num] += 1;
            else:
                hashMap[num] = 1;
        result = sorted(hashMap, key = hashMap.get, reverse=True);
        
        return result[0:k];