class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if(len(nums) == 0):
            return 0;
        length = 0;
        longest = 0;
        numset = set(nums)
        for i in range(len(nums)):
            if(nums[i]-1 not in numset):
                length = 1;
                counter = nums[i]
                while counter+1 in numset:
                    length += 1;
                    counter = counter+1;
            longest = max(longest, length);

        return longest;
        
        
            
