class Solution:
    def findMin(self, nums: List[int]) -> int:
        minIndex = -1;
        for i in range(len(nums)-1):
            if(nums[i+1] < nums[i]):
                minIndex = i+1;
                break;
        
        if minIndex == -1:
            return nums[0];
        return nums[minIndex]