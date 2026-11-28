class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if(len(nums) == 0):
            return False;
        nums.sort();
        lastNum = nums[0];
        for i in range(1,len(nums)):
            if(nums.index(nums[i]) != i):
                return True;
            lastNum = nums[i];
        return False;