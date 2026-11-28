class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numsCopy = [];
        j=0;
        for i in nums:
            if i in numsCopy:
                return True;
            numsCopy.append(i);
        return False;