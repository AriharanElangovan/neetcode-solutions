class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if(len(nums) == 0):
            return 0;
        sortedNums = sorted(nums);
        localCount = 1;
        maxCount = 1;
        for i in range(1,len(sortedNums)):
            if(sortedNums[i] == sortedNums[i-1]+1):
                localCount +=1 
                maxCount = max(localCount, maxCount)
            elif(sortedNums[i] != sortedNums[i-1]):
                localCount = 1

        return maxCount;
        
        
            
