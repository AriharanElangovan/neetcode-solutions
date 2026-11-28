class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        strSumMap = {};
        for i in range(len(nums)):
            if(target - nums[i] in strSumMap):
                return [strSumMap[target - nums[i]], i];
            strSumMap[nums[i]] = i;
        return [-1,-1];