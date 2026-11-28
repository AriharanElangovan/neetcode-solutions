class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsCopy = sorted(nums);
        l= 0;
        r = len(numsCopy)-1;
        while(l != r and r > l):
            sumOfLR = numsCopy[l] + numsCopy[r];
            if(sumOfLR == target):
                break;
            if(sumOfLR < target):
                l+=1;
            else:
                r-=1;
        
        fIndex = nums.index(numsCopy[l]);
        sIndex = nums.index(numsCopy[r]);
        if(fIndex == sIndex):
            sIndex = nums.index(numsCopy[r], nums.index(numsCopy[r])+1)
        if(fIndex < sIndex):
            return [fIndex,sIndex];
        return [sIndex, fIndex];